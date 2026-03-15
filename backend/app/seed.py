import asyncio
import random
from datetime import date, timedelta, datetime

from app.database import engine, async_session, Base
from app.models.user import User, UserRole
from app.models.team import Team, TeamMember, TeamRole
from app.models.project import Project, ProjectStatus
from app.models.board import Board, BoardType
from app.models.sprint import Sprint, SprintStatus
from app.models.epic import Epic, EpicStatus, EpicPriority
from app.models.issue import Issue, IssueType, IssueStatus, IssuePriority
from app.models.comment import Comment
from app.models.time_entry import TimeEntry
from app.models.label import Label, IssueLabel
from app.models.issue_link import IssueLink, LinkType
from app.models.activity import Activity, ActivityAction
from app.services.auth import hash_password

FIRST_NAMES = ["Alice", "Bob", "Charlie", "Diana", "Edward", "Fiona", "George", "Hannah", "Ivan", "Julia"]
LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez"]

TEAM_DATA = [
    ("Engineering", "engineering", "Core engineering team"),
    ("Product", "product", "Product management and design"),
    ("DevOps", "devops", "Infrastructure and deployment"),
]

PROJECT_DATA = [
    ("CloudBoard Platform", "CB", "Main platform development"),
    ("Mobile App", "MA", "iOS and Android mobile application"),
    ("Analytics Engine", "AE", "Data analytics and reporting"),
    ("API Gateway", "AG", "API gateway and authentication"),
    ("Design System", "DS", "Shared UI component library"),
]

EPIC_NAMES = [
    "User Authentication", "Dashboard Redesign", "Performance Optimization",
    "Mobile Responsive", "API v2 Migration", "Search Enhancement",
    "Notification System", "Reporting Module", "Data Export",
    "Integration Hub", "Onboarding Flow", "Settings Overhaul",
    "Accessibility Compliance", "Dark Mode Support", "Real-time Collaboration",
    "Audit Logging", "Role-based Access", "Billing Integration",
    "CI/CD Pipeline", "Monitoring Dashboard",
]

ISSUE_TITLES = [
    "Implement user login with OAuth2", "Fix navigation bar alignment on mobile",
    "Add pagination to issue list", "Create sprint planning view",
    "Design new dashboard layout", "Optimize database queries for reports",
    "Add drag and drop to kanban board", "Implement real-time notifications",
    "Create API endpoint for bulk operations", "Fix memory leak in WebSocket handler",
    "Add unit tests for auth service", "Implement file upload progress bar",
    "Create user profile settings page", "Add search filters for issues",
    "Implement email notification templates", "Fix date picker timezone issue",
    "Add story points estimation view", "Create team management interface",
    "Implement issue commenting system", "Add attachment preview support",
    "Create burndown chart component", "Fix CSS grid layout on Safari",
    "Implement keyboard shortcuts", "Add dark mode toggle",
    "Create onboarding tutorial wizard", "Fix form validation messages",
    "Implement undo/redo for board changes", "Add export to CSV functionality",
    "Create custom field support", "Fix WebSocket reconnection logic",
    "Implement mention system in comments", "Add activity feed filtering",
    "Create project archive functionality", "Fix scroll position on page reload",
    "Implement batch issue update", "Add time tracking widget",
    "Create sprint retrospective view", "Fix modal overlay z-index issue",
    "Implement label color picker", "Add issue dependency visualization",
    "Create workflow automation rules", "Fix image upload size validation",
    "Implement board column WIP limits", "Add sprint velocity prediction",
    "Create integration webhook config", "Fix dropdown menu positioning",
    "Implement issue templates", "Add project roadmap timeline",
    "Create API rate limiting", "Fix concurrent edit conflicts",
    "Implement SSO with SAML", "Add audit log viewer",
    "Create custom dashboard widgets", "Fix email delivery failures",
    "Implement data backup automation", "Add performance monitoring alerts",
    "Create user invitation flow", "Fix chart rendering on Firefox",
    "Implement comment reactions", "Add issue archival policy",
    "Create release notes generator", "Fix API response caching",
    "Implement multi-language support", "Add accessibility screen reader",
    "Create project template system", "Fix timezone conversion errors",
    "Implement smart issue assignment", "Add sprint capacity planning",
    "Create change log automation", "Fix infinite scroll loading",
    "Implement advanced search syntax", "Add cross-project issue linking",
    "Create SLA tracking dashboard", "Fix memory usage in large boards",
    "Implement git branch integration", "Add PR status tracking",
    "Create deployment pipeline view", "Fix notification sound settings",
    "Implement custom issue statuses", "Add subtask progress tracking",
    "Create team workload balancer", "Fix date range picker overlap",
    "Implement issue cloning feature", "Add bulk label assignment",
    "Create project health scorecard", "Fix WebSocket message ordering",
    "Implement smart notifications", "Add issue priority suggestions",
    "Create resource allocation view", "Fix SVG icon scaling issues",
    "Implement time zone auto-detect", "Add epic progress visualization",
    "Create API documentation portal", "Fix session timeout handling",
    "Implement data migration tool", "Add custom report builder",
    "Create test case management", "Fix PDF export formatting",
    "Implement code review integration", "Add sprint goal tracking",
    "Create dependency graph view", "Fix table sort persistence",
]

ISSUE_DESCRIPTIONS = [
    "As a user, I want to be able to perform this action smoothly and efficiently.",
    "This feature needs to be implemented with proper error handling and validation.",
    "The current implementation has performance issues that need to be addressed.",
    "Users have reported this bug multiple times. Needs immediate attention.",
    "This is a critical feature for the upcoming release. High priority.",
    "Need to refactor the existing code to support the new requirements.",
    "The UI needs to be updated to match the latest design specifications.",
    "This task involves updating the API to support the new data model.",
    "Security vulnerability identified. Needs to be patched immediately.",
    "Technical debt that has been accumulating. Time to clean it up.",
]

COMMENT_TEXTS = [
    "I have started working on this. Will update the PR soon.",
    "The design looks great. Let me implement the frontend changes.",
    "Found an edge case we need to handle. Updating the requirements.",
    "Code review feedback addressed. Ready for another look.",
    "This is blocked by the database migration. Moving to next sprint.",
    "Tested on staging and everything works as expected.",
    "Need to discuss the approach with the team before proceeding.",
    "Updated the acceptance criteria based on stakeholder feedback.",
    "Performance benchmarks show 40% improvement after optimization.",
    "Documentation has been updated. Ready for release.",
    "Let me check the compatibility with the existing system.",
    "Fixed the failing tests. CI is green now.",
    "The API changes are backward compatible. No breaking changes.",
    "Added error logging for better debugging in production.",
    "Refactored the component to use the new design system tokens.",
]

LABEL_DATA = [
    ("bug", "#ef4444"), ("feature", "#3b82f6"), ("enhancement", "#8b5cf6"),
    ("documentation", "#06b6d4"), ("performance", "#f59e0b"), ("security", "#dc2626"),
    ("ui/ux", "#ec4899"), ("backend", "#10b981"), ("frontend", "#6366f1"),
    ("infrastructure", "#78716c"), ("testing", "#84cc16"), ("refactor", "#14b8a6"),
]

KANBAN_COLUMNS = [
    {"name": "Backlog", "status_mapping": ["backlog"], "wip_limit": None, "order": 0},
    {"name": "To Do", "status_mapping": ["todo"], "wip_limit": None, "order": 1},
    {"name": "In Progress", "status_mapping": ["in_progress"], "wip_limit": 5, "order": 2},
    {"name": "In Review", "status_mapping": ["in_review"], "wip_limit": 3, "order": 3},
    {"name": "Done", "status_mapping": ["done", "cancelled"], "wip_limit": None, "order": 4},
]

SCRUM_COLUMNS = [
    {"name": "To Do", "status_mapping": ["backlog", "todo"], "wip_limit": None, "order": 0},
    {"name": "In Progress", "status_mapping": ["in_progress"], "wip_limit": None, "order": 1},
    {"name": "In Review", "status_mapping": ["in_review"], "wip_limit": None, "order": 2},
    {"name": "Done", "status_mapping": ["done"], "wip_limit": None, "order": 3},
]


async def seed():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as session:
        users = []
        for i in range(10):
            user = User(
                email=f"{FIRST_NAMES[i].lower()}.{LAST_NAMES[i].lower()}@cloudboard.io",
                username=FIRST_NAMES[i].lower() + LAST_NAMES[i].lower()[:3],
                full_name=f"{FIRST_NAMES[i]} {LAST_NAMES[i]}",
                hashed_password=hash_password("password123"),
                avatar_url=f"https://api.dicebear.com/7.x/avataaars/svg?seed={FIRST_NAMES[i]}",
                role=UserRole.ADMIN if i == 0 else UserRole.MEMBER,
                is_active=True,
            )
            session.add(user)
            users.append(user)
        await session.flush()

        teams = []
        for i, (name, slug, desc) in enumerate(TEAM_DATA):
            team = Team(
                name=name,
                slug=slug,
                description=desc,
                owner_id=users[i].id,
            )
            session.add(team)
            teams.append(team)
        await session.flush()

        for team in teams:
            session.add(TeamMember(team_id=team.id, user_id=team.owner_id, role=TeamRole.OWNER))
            member_pool = [u for u in users if u.id != team.owner_id]
            for member_user in random.sample(member_pool, min(5, len(member_pool))):
                session.add(TeamMember(team_id=team.id, user_id=member_user.id, role=TeamRole.MEMBER))
        await session.flush()

        projects = []
        for i, (name, key, desc) in enumerate(PROJECT_DATA):
            project = Project(
                name=name,
                key=key,
                description=desc,
                team_id=teams[i % len(teams)].id,
                lead_id=users[i % len(users)].id,
                default_assignee_id=users[(i + 1) % len(users)].id,
                status=ProjectStatus.ACTIVE,
                issue_counter=0,
            )
            session.add(project)
            projects.append(project)
        await session.flush()

        boards = []
        for i, project in enumerate(projects):
            board_type = BoardType.SCRUM if i % 2 == 0 else BoardType.KANBAN
            board = Board(
                name=f"{project.name} Board",
                project_id=project.id,
                board_type=board_type,
                columns=SCRUM_COLUMNS if board_type == BoardType.SCRUM else KANBAN_COLUMNS,
            )
            session.add(board)
            boards.append(board)
        await session.flush()

        sprints = []
        today = date.today()
        for project in projects:
            for j in range(3):
                start = today - timedelta(days=(3 - j) * 14)
                end = start + timedelta(days=13)
                if j == 0:
                    s_status = SprintStatus.COMPLETED
                elif j == 1:
                    s_status = SprintStatus.ACTIVE
                else:
                    s_status = SprintStatus.PLANNING

                sprint = Sprint(
                    name=f"{project.name} Sprint {j + 1}",
                    project_id=project.id,
                    goal=f"Complete milestone {j + 1} deliverables",
                    start_date=start if s_status != SprintStatus.PLANNING else None,
                    end_date=end if s_status == SprintStatus.COMPLETED else None,
                    status=s_status,
                )
                session.add(sprint)
                sprints.append(sprint)
        await session.flush()

        epics = []
        for i, epic_name in enumerate(EPIC_NAMES):
            project = projects[i % len(projects)]
            epic = Epic(
                name=epic_name,
                key=f"{project.key}-E{i + 1}",
                description=f"Epic for {epic_name} feature development",
                project_id=project.id,
                status=random.choice(list(EpicStatus)),
                priority=random.choice(list(EpicPriority)),
                start_date=today - timedelta(days=random.randint(1, 60)),
                target_date=today + timedelta(days=random.randint(14, 90)),
                color=random.choice(["#ef4444", "#3b82f6", "#8b5cf6", "#10b981", "#f59e0b", "#ec4899"]),
            )
            session.add(epic)
            epics.append(epic)
        await session.flush()

        all_labels = []
        for project in projects:
            for name, color in LABEL_DATA:
                label = Label(name=name, color=color, project_id=project.id)
                session.add(label)
                all_labels.append(label)
        await session.flush()

        issues = []
        issue_counter = {p.id: 0 for p in projects}

        total_issues_to_create = 500
        for i in range(total_issues_to_create):
            project = projects[i % len(projects)]
            issue_counter[project.id] += 1
            project_sprints = [s for s in sprints if s.project_id == project.id]
            project_epics = [e for e in epics if e.project_id == project.id]
            project_boards = [b for b in boards if b.project_id == project.id]

            issue = Issue(
                key=f"{project.key}-{issue_counter[project.id]}",
                title=ISSUE_TITLES[i % len(ISSUE_TITLES)] if i < len(ISSUE_TITLES) else f"{random.choice(ISSUE_TITLES).rsplit(' ', 1)[0]} (iteration {i // len(ISSUE_TITLES) + 1})",
                description=random.choice(ISSUE_DESCRIPTIONS),
                issue_type=random.choice([IssueType.STORY, IssueType.BUG, IssueType.TASK]),
                status=random.choice(list(IssueStatus)),
                priority=random.choice(list(IssuePriority)),
                story_points=random.choice([1, 2, 3, 5, 8, 13, None]),
                original_estimate=random.choice([30, 60, 120, 240, 480, None]),
                time_spent=random.choice([0, 15, 30, 60, 120, 240]),
                project_id=project.id,
                board_id=project_boards[0].id if project_boards else None,
                sprint_id=random.choice(project_sprints).id if project_sprints and random.random() > 0.2 else None,
                epic_id=random.choice(project_epics).id if project_epics and random.random() > 0.3 else None,
                assignee_id=random.choice(users).id if random.random() > 0.1 else None,
                reporter_id=random.choice(users).id,
                position=i,
                due_date=today + timedelta(days=random.randint(-10, 30)) if random.random() > 0.4 else None,
            )
            session.add(issue)
            issues.append(issue)

        for project in projects:
            project.issue_counter = issue_counter[project.id]

        await session.flush()

        subtask_titles = [
            "Write unit tests", "Update documentation", "Code review changes",
            "Fix linting errors", "Add error handling", "Update API types",
            "Write integration tests", "Update changelog", "Add loading states",
            "Handle edge cases",
        ]
        for i in range(50):
            parent = random.choice(issues[:80])
            project = next(p for p in projects if p.id == parent.project_id)
            issue_counter[project.id] += 1
            project.issue_counter = issue_counter[project.id]

            subtask = Issue(
                key=f"{project.key}-{issue_counter[project.id]}",
                title=random.choice(subtask_titles),
                description="Subtask for parent issue",
                issue_type=IssueType.SUBTASK,
                status=random.choice(list(IssueStatus)),
                priority=parent.priority,
                project_id=parent.project_id,
                board_id=parent.board_id,
                sprint_id=parent.sprint_id,
                parent_id=parent.id,
                assignee_id=parent.assignee_id,
                reporter_id=parent.reporter_id,
                position=i,
            )
            session.add(subtask)
            issues.append(subtask)
        await session.flush()

        for i in range(200):
            issue = random.choice(issues)
            comment = Comment(
                content=random.choice(COMMENT_TEXTS),
                issue_id=issue.id,
                author_id=random.choice(users).id,
            )
            session.add(comment)
        await session.flush()

        for i in range(30):
            parent_comments_result = await session.execute(
                __import__("sqlalchemy").select(Comment).where(Comment.parent_id.is_(None)).limit(100)
            )
            parent_comments = list(parent_comments_result.scalars().all())
            if parent_comments:
                parent = random.choice(parent_comments)
                reply = Comment(
                    content=random.choice(COMMENT_TEXTS),
                    issue_id=parent.issue_id,
                    author_id=random.choice(users).id,
                    parent_id=parent.id,
                )
                session.add(reply)
        await session.flush()

        for i in range(300):
            issue = random.choice(issues)
            entry = TimeEntry(
                issue_id=issue.id,
                user_id=random.choice(users).id,
                description=random.choice([
                    "Development work", "Code review", "Testing",
                    "Bug investigation", "Documentation", "Meeting",
                    "Design review", "Deployment", "Pair programming",
                ]),
                time_spent=random.choice([15, 30, 45, 60, 90, 120, 180, 240]),
                date_logged=today - timedelta(days=random.randint(0, 30)),
            )
            session.add(entry)
        await session.flush()

        project_labels = {}
        for label in all_labels:
            if label.project_id not in project_labels:
                project_labels[label.project_id] = []
            project_labels[label.project_id].append(label)

        for issue in issues:
            if random.random() > 0.3 and issue.project_id in project_labels:
                labels_for_project = project_labels[issue.project_id]
                num_labels = random.randint(1, 3)
                selected = random.sample(labels_for_project, min(num_labels, len(labels_for_project)))
                for label in selected:
                    session.add(IssueLabel(issue_id=issue.id, label_id=label.id))
        await session.flush()

        link_types = list(LinkType)
        linked_pairs = set()
        for i in range(60):
            source = random.choice(issues)
            target = random.choice(issues)
            if source.id != target.id and (source.id, target.id) not in linked_pairs:
                linked_pairs.add((source.id, target.id))
                link = IssueLink(
                    source_issue_id=source.id,
                    target_issue_id=target.id,
                    link_type=random.choice(link_types),
                )
                session.add(link)
        await session.flush()

        actions = list(ActivityAction)
        for issue in issues:
            activity = Activity(
                issue_id=issue.id,
                user_id=issue.reporter_id,
                action=ActivityAction.CREATED,
            )
            session.add(activity)

        for i in range(500):
            issue = random.choice(issues)
            action = random.choice(actions)
            activity = Activity(
                issue_id=issue.id,
                user_id=random.choice(users).id,
                action=action,
                field_changed="status" if action == ActivityAction.STATUS_CHANGED else None,
                old_value=random.choice(["backlog", "todo", "in_progress"]) if action == ActivityAction.STATUS_CHANGED else None,
                new_value=random.choice(["in_progress", "in_review", "done"]) if action == ActivityAction.STATUS_CHANGED else None,
            )
            session.add(activity)
        await session.flush()

        await session.commit()
        print(f"Seeded {len(users)} users")
        print(f"Seeded {len(teams)} teams")
        print(f"Seeded {len(projects)} projects")
        print(f"Seeded {len(boards)} boards")
        print(f"Seeded {len(sprints)} sprints")
        print(f"Seeded {len(epics)} epics")
        print(f"Seeded {len(issues)} issues")
        print(f"Seeded {len(all_labels)} labels")
        print("Seeded comments, time entries, links, and activities")
        print("Done!")


if __name__ == "__main__":
    asyncio.run(seed())
