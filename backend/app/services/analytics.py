from datetime import date, timedelta, datetime

from sqlalchemy import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.issue import Issue, IssueStatus
from app.models.sprint import Sprint, SprintStatus
from app.models.activity import Activity, ActivityAction


async def velocity_chart(db: AsyncSession, project_id: int, num_sprints: int = 6) -> list[dict]:
    result = await db.execute(
        select(Sprint)
        .where(
            Sprint.project_id == project_id,
            Sprint.status == SprintStatus.COMPLETED,
        )
        .order_by(Sprint.end_date.desc())
        .limit(num_sprints)
    )
    sprints = list(result.scalars().all())
    sprints.reverse()

    velocity_data = []
    for sprint in sprints:
        committed_result = await db.execute(
            select(func.coalesce(func.sum(Issue.story_points), 0))
            .where(Issue.sprint_id == sprint.id)
        )
        committed = committed_result.scalar() or 0

        completed_result = await db.execute(
            select(func.coalesce(func.sum(Issue.story_points), 0))
            .where(
                Issue.sprint_id == sprint.id,
                Issue.status == IssueStatus.DONE,
            )
        )
        completed = completed_result.scalar() or 0

        velocity_data.append({
            "sprint_id": sprint.id,
            "sprint_name": sprint.name,
            "committed": committed,
            "completed": completed,
            "start_date": sprint.start_date.isoformat() if sprint.start_date else None,
            "end_date": sprint.end_date.isoformat() if sprint.end_date else None,
        })

    return velocity_data


async def burndown_chart(db: AsyncSession, sprint_id: int) -> list[dict]:
    sprint_result = await db.execute(select(Sprint).where(Sprint.id == sprint_id))
    sprint = sprint_result.scalar_one_or_none()
    if not sprint or not sprint.start_date or not sprint.end_date:
        return []

    total_result = await db.execute(
        select(func.coalesce(func.sum(Issue.story_points), 0))
        .where(Issue.sprint_id == sprint_id)
    )
    total_points = total_result.scalar() or 0

    burndown_data = []
    current_date = sprint.start_date
    end = sprint.end_date if sprint.status == SprintStatus.COMPLETED else date.today()

    while current_date <= end:
        completed_result = await db.execute(
            select(func.coalesce(func.sum(Issue.story_points), 0))
            .where(
                Issue.sprint_id == sprint_id,
                Issue.status == IssueStatus.DONE,
                Issue.updated_at <= datetime.combine(current_date, datetime.max.time()),
            )
        )
        completed = completed_result.scalar() or 0

        burndown_data.append({
            "date": current_date.isoformat(),
            "remaining": total_points - completed,
            "ideal": max(0, total_points - (total_points * (
                (current_date - sprint.start_date).days /
                max(1, (sprint.end_date - sprint.start_date).days)
            ))),
        })
        current_date += timedelta(days=1)

    return burndown_data


async def cycle_time(db: AsyncSession, project_id: int, days: int = 30) -> dict:
    since = datetime.now() - timedelta(days=days)

    start_activities = await db.execute(
        select(Activity)
        .where(
            Activity.action == ActivityAction.STATUS_CHANGED,
            Activity.new_value == "in_progress",
            Activity.created_at >= since,
        )
        .join(Issue, Issue.id == Activity.issue_id)
        .where(Issue.project_id == project_id)
    )
    starts = {a.issue_id: a.created_at for a in start_activities.scalars().all()}

    end_activities = await db.execute(
        select(Activity)
        .where(
            Activity.action == ActivityAction.STATUS_CHANGED,
            Activity.new_value == "done",
            Activity.created_at >= since,
        )
        .join(Issue, Issue.id == Activity.issue_id)
        .where(Issue.project_id == project_id)
    )
    ends = {a.issue_id: a.created_at for a in end_activities.scalars().all()}

    cycle_times = []
    for issue_id, end_time in ends.items():
        if issue_id in starts:
            delta = (end_time - starts[issue_id]).total_seconds() / 3600
            cycle_times.append(delta)

    avg_cycle = sum(cycle_times) / len(cycle_times) if cycle_times else 0

    return {
        "average_hours": round(avg_cycle, 2),
        "median_hours": round(sorted(cycle_times)[len(cycle_times) // 2], 2) if cycle_times else 0,
        "total_completed": len(cycle_times),
        "period_days": days,
    }


async def cumulative_flow(db: AsyncSession, project_id: int, days: int = 30) -> list[dict]:
    start_date = date.today() - timedelta(days=days)
    flow_data = []

    current = start_date
    statuses = ["backlog", "todo", "in_progress", "in_review", "done", "cancelled"]

    while current <= date.today():
        day_data = {"date": current.isoformat()}
        for s in statuses:
            count_result = await db.execute(
                select(func.count(Issue.id))
                .where(
                    Issue.project_id == project_id,
                    Issue.status == s,
                    Issue.created_at <= datetime.combine(current, datetime.max.time()),
                )
            )
            day_data[s] = count_result.scalar() or 0
        flow_data.append(day_data)
        current += timedelta(days=1)

    return flow_data


async def workload(db: AsyncSession, project_id: int) -> list[dict]:
    from app.models.user import User

    result = await db.execute(
        select(
            Issue.assignee_id,
            User.full_name,
            User.username,
            func.count(Issue.id).label("total_issues"),
            func.coalesce(func.sum(Issue.story_points), 0).label("total_points"),
        )
        .join(User, User.id == Issue.assignee_id)
        .where(
            Issue.project_id == project_id,
            Issue.assignee_id.isnot(None),
            Issue.status.notin_([IssueStatus.DONE, IssueStatus.CANCELLED]),
        )
        .group_by(Issue.assignee_id, User.full_name, User.username)
    )

    workload_data = []
    for row in result.all():
        workload_data.append({
            "user_id": row[0],
            "full_name": row[1],
            "username": row[2],
            "total_issues": row[3],
            "total_points": row[4],
        })

    return workload_data
