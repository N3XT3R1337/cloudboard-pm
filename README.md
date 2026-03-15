<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:6366f1,50:8b5cf6,100:a78bfa&height=250&section=header&text=CloudBoard%20PM&fontSize=60&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Enterprise%20Project%20Management%20Platform&descSize=18&descAlignY=55" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/N3XT3R1337/cloudboard-pm">
    <img src="https://readme-typing-svg.herokuapp.com?font=JetBrains+Mono&weight=700&size=28&duration=3000&pause=1000&color=A78BFA&center=true&vCenter=true&multiline=true&repeat=true&width=700&height=80&lines=CloudBoard+PM;Sprints+%E2%80%A2+Kanban+%E2%80%A2+Gantt+%E2%80%A2+Analytics" alt="Typing SVG" />
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Vue.js_3-4FC08D?style=for-the-badge&logo=vuedotjs&logoColor=white" alt="Vue.js" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy" />
  <img src="https://img.shields.io/badge/Pinia-FFD859?style=for-the-badge&logo=vuedotjs&logoColor=black" alt="Pinia" />
  <img src="https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white" alt="Chart.js" />
  <img src="https://img.shields.io/badge/WebSocket-010101?style=for-the-badge&logo=socketdotio&logoColor=white" alt="WebSocket" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
</p>

<br/>

<table align="center">
<tr>
<td align="center"><b>🏗️ Architecture</b></td>
<td align="center"><b>📊 Scale</b></td>
<td align="center"><b>⚡ Performance</b></td>
<td align="center"><b>🔄 Real-time</b></td>
</tr>
<tr>
<td align="center">Full-Stack SaaS</td>
<td align="center">70+ API Endpoints</td>
<td align="center">Virtual Scroll 1000+</td>
<td align="center">WebSocket Updates</td>
</tr>
<tr>
<td align="center"><b>🧩 Components</b></td>
<td align="center"><b>📈 Analytics</b></td>
<td align="center"><b>🧪 Testing</b></td>
<td align="center"><b>📦 Lines</b></td>
</tr>
<tr>
<td align="center">50+ Vue Components</td>
<td align="center">5 Chart Types</td>
<td align="center">60+ Tests</td>
<td align="center">9000+ Lines</td>
</tr>
</table>

<br/>

---

<h2>📑 Table of Contents</h2>

<p align="center">
<a href="#-features">Features</a> •
<a href="#-architecture">Architecture</a> •
<a href="#-quick-start">Quick Start</a> •
<a href="#-project-structure">Project Structure</a> •
<a href="#-tech-stack">Tech Stack</a> •
<a href="#-api-reference">API Reference</a> •
<a href="#-screenshots">Screenshots</a> •
<a href="#-license">License</a>
</p>

---

<h2 id="-features">✨ Features</h2>

<table>
<tr>
<td width="50%">

<h3>🗂️ Project Management</h3>

- **Kanban Boards** — Drag-and-drop cards between configurable columns with WIP limits
- **Sprint Planning** — Plan, start, and complete sprints with burndown tracking
- **Backlog Management** — Prioritize and organize issues across sprints
- **Epic Tracking** — Group issues into epics with progress visualization
- **Issue Workflow** — Configurable status transitions with validation engine

</td>
<td width="50%">

<h3>📊 Analytics & Charts</h3>

- **Burndown Charts** — Track sprint progress with ideal vs actual burndown
- **Velocity Charts** — Measure team velocity across sprints
- **Cumulative Flow** — Visualize work distribution over time
- **Cycle Time Analysis** — Identify bottlenecks in your workflow
- **Workload Heatmap** — Balance work across team members

</td>
</tr>
<tr>
<td width="50%">

<h3>⏱️ Time & Tracking</h3>

- **Time Tracking** — Log time against issues with detailed reports
- **Story Points** — Estimate and track effort with story points
- **Gantt Charts** — SVG-based timeline visualization with dependencies
- **Activity Feed** — Full audit trail of all changes
- **Custom Labels** — Color-coded labels for issue categorization

</td>
<td width="50%">

<h3>🚀 Advanced Features</h3>

- **Real-time Updates** — WebSocket-powered live board synchronization
- **JQL-like Search** — Powerful query language for filtering issues
- **Virtual Scrolling** — Handle 1000+ issues with smooth performance
- **Keyboard Navigation** — Full keyboard shortcuts (j/k, Enter, /)
- **Inline Editing** — Click-to-edit any field without opening modals

</td>
</tr>
</table>

---

<h2 id="-architecture">🏗️ Architecture</h2>

<details>
<summary><b>Click to expand architecture diagram</b></summary>

```mermaid
graph TB
    subgraph Frontend["Vue 3 + TypeScript Frontend"]
        UI[Components<br/>50+ Vue SFCs]
        Store[Pinia Stores<br/>State Management]
        API[API Layer<br/>Axios Client]
        WS[WebSocket Client<br/>Real-time Updates]
        Router[Vue Router<br/>Navigation Guards]
    end

    subgraph Backend["FastAPI Backend"]
        Routes[API Routers<br/>70+ Endpoints]
        Services[Service Layer<br/>Business Logic]
        Models[SQLAlchemy Models<br/>14 Entities]
        WSServer[WebSocket Server<br/>Board Updates]
        QP[Query Parser<br/>JQL-like Search]
        WF[Workflow Engine<br/>Status Transitions]
        AN[Analytics Engine<br/>Charts & Reports]
    end

    subgraph Database["Data Layer"]
        SQLite[(SQLite<br/>aiosqlite)]
    end

    UI --> Store
    Store --> API
    Store --> WS
    UI --> Router
    API --> Routes
    WS --> WSServer
    Routes --> Services
    Services --> Models
    Services --> QP
    Services --> WF
    Services --> AN
    Models --> SQLite

    style Frontend fill:#1e1b4b,stroke:#6366f1,color:#e2e8f0
    style Backend fill:#1e1b4b,stroke:#8b5cf6,color:#e2e8f0
    style Database fill:#1e1b4b,stroke:#a78bfa,color:#e2e8f0
```

</details>

---

<h2 id="-quick-start">🚀 Quick Start</h2>

**Option 1: Docker (Recommended)**

```bash
git clone https://github.com/N3XT3R1337/cloudboard-pm.git && cd cloudboard-pm
docker-compose up --build -d
# App available at http://localhost:5173
```

**Option 2: Local Development**

```bash
git clone https://github.com/N3XT3R1337/cloudboard-pm.git && cd cloudboard-pm
make install && make seed && make dev
# Backend: http://localhost:8000 | Frontend: http://localhost:5173
```

**Option 3: Manual Setup**

```bash
# Backend
cd backend && python -m venv venv && source venv/bin/activate
pip install -r requirements.txt && python -m app.seed
uvicorn app.main:app --reload --port 8000

# Frontend (new terminal)
cd frontend && npm install && npm run dev
```

---

<h2 id="-project-structure">📁 Project Structure</h2>

```
cloudboard-pm/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application entry
│   │   ├── config.py            # Environment configuration
│   │   ├── database.py          # Async SQLAlchemy setup
│   │   ├── seed.py              # Database seeder (500+ issues)
│   │   ├── models/              # SQLAlchemy ORM models
│   │   │   ├── user.py          # User & authentication
│   │   │   ├── team.py          # Teams & members
│   │   │   ├── project.py       # Projects
│   │   │   ├── board.py         # Kanban/Scrum boards
│   │   │   ├── sprint.py        # Sprint management
│   │   │   ├── epic.py          # Epic tracking
│   │   │   ├── issue.py         # Issues (12+ fields)
│   │   │   ├── comment.py       # Threaded comments
│   │   │   ├── attachment.py    # File attachments
│   │   │   ├── time_entry.py    # Time tracking entries
│   │   │   ├── label.py         # Labels & associations
│   │   │   ├── issue_link.py    # Issue relationships
│   │   │   └── activity.py      # Activity audit log
│   │   ├── schemas/             # Pydantic request/response
│   │   ├── services/            # Business logic layer
│   │   │   ├── workflow.py      # Status transition engine
│   │   │   ├── query_parser.py  # JQL-like query parser
│   │   │   └── analytics.py     # Charts & reports
│   │   └── routers/             # API endpoint handlers
│   │       ├── auth.py          # Authentication (4 endpoints)
│   │       ├── users.py         # User management (5)
│   │       ├── teams.py         # Team operations (7)
│   │       ├── projects.py      # Project CRUD (6)
│   │       ├── boards.py        # Board management (6)
│   │       ├── sprints.py       # Sprint lifecycle (8)
│   │       ├── epics.py         # Epic management (6)
│   │       ├── issues.py        # Issue operations (12)
│   │       ├── comments.py      # Comment threads (5)
│   │       ├── attachments.py   # File handling (4)
│   │       ├── time_entries.py  # Time tracking (6)
│   │       ├── labels.py        # Label management (5)
│   │       ├── analytics.py     # Analytics data (5)
│   │       ├── search.py        # JQL search (2)
│   │       └── websocket.py     # Real-time updates
│   ├── tests/                   # Pytest test suite
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── main.ts              # App bootstrap
│   │   ├── App.vue              # Root component
│   │   ├── router/              # Vue Router config
│   │   ├── stores/              # Pinia state stores
│   │   ├── api/                 # API client layer
│   │   ├── types/               # TypeScript definitions
│   │   ├── composables/         # Vue composables
│   │   ├── utils/               # Utility functions
│   │   ├── views/               # Page components (14)
│   │   └── components/          # UI components (50+)
│   │       ├── layout/          # App shell
│   │       ├── board/           # Kanban & sprint boards
│   │       ├── backlog/         # Backlog management
│   │       ├── issue/           # Issue views & forms
│   │       ├── sprint/          # Sprint widgets
│   │       ├── epic/            # Epic components
│   │       ├── charts/          # Analytics charts
│   │       ├── time/            # Time tracking
│   │       ├── comments/        # Comment system
│   │       └── common/          # Shared UI components
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml
├── Makefile
├── LICENSE
└── README.md
```

---

<h2 id="-tech-stack">🛠️ Tech Stack</h2>

<table align="center">
<tr>
<td align="center" width="25%"><h4>Backend</h4></td>
<td align="center" width="25%"><h4>Frontend</h4></td>
<td align="center" width="25%"><h4>Data</h4></td>
<td align="center" width="25%"><h4>DevOps</h4></td>
</tr>
<tr>
<td align="center">
<img src="https://img.shields.io/badge/Python_3.11-3776AB?style=flat-square&logo=python&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/Uvicorn-499848?style=flat-square&logo=gunicorn&logoColor=white" /><br/>
</td>
<td align="center">
<img src="https://img.shields.io/badge/Vue_3-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/Pinia-FFD859?style=flat-square&logo=vuedotjs&logoColor=black" /><br/>
<img src="https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/Chart.js-FF6384?style=flat-square&logo=chartdotjs&logoColor=white" /><br/>
</td>
<td align="center">
<img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/aiosqlite-3776AB?style=flat-square&logo=python&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/JWT-000000?style=flat-square&logo=jsonwebtokens&logoColor=white" /><br/>
</td>
<td align="center">
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=white" /><br/>
<img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" /><br/>
</td>
</tr>
</table>

---

<h2 id="-api-reference">📡 API Reference</h2>

<details>
<summary><b>Authentication (4 endpoints)</b></summary>

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/auth/register` | Register new user |
| `POST` | `/api/auth/login` | Login and get JWT token |
| `GET` | `/api/auth/me` | Get current user profile |
| `PUT` | `/api/auth/me` | Update current user profile |

</details>

<details>
<summary><b>Issues (12 endpoints)</b></summary>

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/issues` | Create new issue |
| `GET` | `/api/issues` | List issues with filters |
| `GET` | `/api/issues/{id}` | Get issue details |
| `PUT` | `/api/issues/{id}` | Update issue |
| `DELETE` | `/api/issues/{id}` | Delete issue |
| `PUT` | `/api/issues/{id}/status` | Change issue status |
| `PUT` | `/api/issues/{id}/assign` | Assign issue |
| `PUT` | `/api/issues/{id}/move` | Move issue (sprint/position) |
| `POST` | `/api/issues/{id}/link` | Create issue link |
| `GET` | `/api/issues/{id}/links` | Get issue links |
| `GET` | `/api/issues/{id}/subtasks` | Get subtasks |
| `GET` | `/api/issues/{id}/activity` | Get activity history |

</details>

<details>
<summary><b>Sprints (8 endpoints)</b></summary>

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/sprints` | Create sprint |
| `GET` | `/api/sprints` | List sprints |
| `GET` | `/api/sprints/{id}` | Get sprint details |
| `PUT` | `/api/sprints/{id}` | Update sprint |
| `DELETE` | `/api/sprints/{id}` | Delete sprint |
| `POST` | `/api/sprints/{id}/start` | Start sprint |
| `POST` | `/api/sprints/{id}/complete` | Complete sprint |
| `GET` | `/api/sprints/{id}/issues` | Get sprint issues |

</details>

<details>
<summary><b>Analytics (5 endpoints)</b></summary>

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/analytics/velocity/{project_id}` | Velocity chart data |
| `GET` | `/api/analytics/burndown/{sprint_id}` | Burndown chart data |
| `GET` | `/api/analytics/cycle-time/{project_id}` | Cycle time metrics |
| `GET` | `/api/analytics/cumulative-flow/{project_id}` | Cumulative flow data |
| `GET` | `/api/analytics/workload/{project_id}` | Workload distribution |

</details>

<details>
<summary><b>All Other Endpoints (42 endpoints)</b></summary>

| Group | Count | Endpoints |
|-------|-------|-----------|
| Users | 5 | CRUD + activity feed |
| Teams | 7 | CRUD + member management |
| Projects | 6 | CRUD + statistics |
| Boards | 6 | CRUD + column config |
| Epics | 6 | CRUD + issue listing |
| Comments | 5 | CRUD + threaded replies |
| Attachments | 4 | Upload, list, get, delete |
| Time Entries | 6 | CRUD + issue time logs |
| Labels | 5 | CRUD + issue assignment |
| Search | 2 | JQL query + suggestions |
| WebSocket | 1 | Real-time board updates |

</details>

---

<h2 id="-screenshots">📸 Screenshots</h2>

<table>
<tr>
<td align="center"><b>Kanban Board</b><br/><sub>Drag-and-drop issue management with WIP limits</sub></td>
<td align="center"><b>Backlog View</b><br/><sub>Sprint planning with drag-to-assign</sub></td>
</tr>
<tr>
<td align="center"><b>Analytics Dashboard</b><br/><sub>Burndown, velocity, and cumulative flow charts</sub></td>
<td align="center"><b>Gantt Chart</b><br/><sub>Timeline view with dependencies</sub></td>
</tr>
</table>

---

<h2 id="-license">📄 License</h2>

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:6366f1,50:8b5cf6,100:a78bfa&height=120&section=footer" width="100%" />
</p>

<p align="center">
  Built with ❤️ by <a href="https://github.com/N3XT3R1337"><b>panaceya</b></a>
</p>

<p align="center">
  <a href="https://github.com/N3XT3R1337">
    <img src="https://img.shields.io/badge/GitHub-N3XT3R1337-6366f1?style=for-the-badge&logo=github" alt="GitHub" />
  </a>
</p>
