export enum IssueType {
  STORY = 'story',
  BUG = 'bug',
  TASK = 'task',
  EPIC = 'epic',
  SUBTASK = 'subtask'
}

export enum IssueStatus {
  BACKLOG = 'backlog',
  TODO = 'todo',
  IN_PROGRESS = 'in_progress',
  IN_REVIEW = 'in_review',
  DONE = 'done',
  CANCELLED = 'cancelled'
}

export enum IssuePriority {
  CRITICAL = 'critical',
  HIGH = 'high',
  MEDIUM = 'medium',
  LOW = 'low',
  NONE = 'none'
}

export enum SprintStatus {
  PLANNING = 'planning',
  ACTIVE = 'active',
  COMPLETED = 'completed'
}

export enum BoardType {
  KANBAN = 'kanban',
  SCRUM = 'scrum'
}

export interface User {
  id: string
  email: string
  username: string
  displayName: string
  avatarUrl: string | null
  createdAt: string
  updatedAt: string
}

export interface Team {
  id: string
  name: string
  description: string
  members: TeamMember[]
  createdAt: string
  updatedAt: string
}

export interface TeamMember {
  id: string
  userId: string
  user: User
  teamId: string
  role: string
  joinedAt: string
}

export interface Project {
  id: string
  name: string
  key: string
  description: string
  leadId: string
  lead: User | null
  teamId: string | null
  team: Team | null
  boardType: BoardType
  createdAt: string
  updatedAt: string
}

export interface Board {
  id: string
  name: string
  projectId: string
  type: BoardType
  columns: BoardColumn[]
  createdAt: string
  updatedAt: string
}

export interface BoardColumn {
  id: string
  boardId: string
  name: string
  position: number
  status: IssueStatus
  wipLimit: number | null
  color: string
}

export interface Sprint {
  id: string
  projectId: string
  name: string
  goal: string
  status: SprintStatus
  startDate: string | null
  endDate: string | null
  completedAt: string | null
  issues: Issue[]
  createdAt: string
  updatedAt: string
}

export interface Epic {
  id: string
  projectId: string
  name: string
  description: string
  color: string
  startDate: string | null
  endDate: string | null
  issues: Issue[]
  progress: number
  createdAt: string
  updatedAt: string
}

export interface Issue {
  id: string
  projectId: string
  key: string
  title: string
  description: string
  type: IssueType
  status: IssueStatus
  priority: IssuePriority
  storyPoints: number | null
  assigneeId: string | null
  assignee: User | null
  reporterId: string
  reporter: User | null
  sprintId: string | null
  epicId: string | null
  epic: Epic | null
  parentId: string | null
  subtasks: Issue[]
  labels: Label[]
  links: IssueLink[]
  attachments: Attachment[]
  timeEntries: TimeEntry[]
  position: number
  dueDate: string | null
  estimateHours: number | null
  createdAt: string
  updatedAt: string
}

export interface Comment {
  id: string
  issueId: string
  authorId: string
  author: User
  body: string
  createdAt: string
  updatedAt: string
}

export interface Attachment {
  id: string
  issueId: string
  filename: string
  url: string
  size: number
  contentType: string
  uploadedById: string
  uploadedBy: User
  createdAt: string
}

export interface TimeEntry {
  id: string
  issueId: string
  userId: string
  user: User
  hours: number
  description: string
  date: string
  createdAt: string
  updatedAt: string
}

export interface Label {
  id: string
  projectId: string
  name: string
  color: string
}

export interface IssueLink {
  id: string
  sourceIssueId: string
  targetIssueId: string
  sourceIssue: Issue | null
  targetIssue: Issue | null
  linkType: string
}

export interface Activity {
  id: string
  issueId: string
  userId: string
  user: User
  action: string
  field: string | null
  oldValue: string | null
  newValue: string | null
  createdAt: string
}

export interface IssueFilter {
  status?: IssueStatus[]
  priority?: IssuePriority[]
  type?: IssueType[]
  assigneeId?: string[]
  labelId?: string[]
  sprintId?: string
  epicId?: string
  search?: string
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  pageSize: number
  totalPages: number
}

export interface BurndownData {
  date: string
  ideal: number
  actual: number
}

export interface VelocityData {
  sprint: string
  committed: number
  completed: number
}

export interface CumulativeFlowData {
  date: string
  backlog: number
  todo: number
  inProgress: number
  inReview: number
  done: number
}

export interface CycleTimeData {
  issueKey: string
  cycleTime: number
  completedAt: string
}

export interface WorkloadEntry {
  userId: string
  userName: string
  periods: { period: string; points: number; hours: number }[]
}

export interface GanttItem {
  id: string
  name: string
  startDate: string
  endDate: string
  progress: number
  dependencies: string[]
  color: string
  type: 'epic' | 'issue'
}

export interface FilterPreset {
  id: string
  name: string
  filter: IssueFilter
}

export interface MenuItem {
  label: string
  icon?: string
  action: () => void
  disabled?: boolean
  separator?: boolean
}

export interface WebSocketMessage {
  type: string
  payload: Record<string, unknown>
}

export interface AnalyticsData {
  burndown: BurndownData[]
  velocity: VelocityData[]
  cumulativeFlow: CumulativeFlowData[]
  cycleTime: CycleTimeData[]
  workload: WorkloadEntry[]
}

export interface SearchResult {
  issues: Issue[]
  total: number
}

export interface LoginPayload {
  email: string
  password: string
}

export interface RegisterPayload {
  email: string
  username: string
  displayName: string
  password: string
}

export interface AuthResponse {
  token: string
  user: User
}
