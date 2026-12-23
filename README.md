
<div align="center">

# 🛡️ S E N T I N E L G A T E  4 2 0

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=23&pause=1000&color=00E5FF&center=true&vCenter=true&width=650&lines=Intelligent+API+Defense+System;Real-Time+Traffic+Intelligence;Monitor.+Throttle.+Protect.;Built+for+the+Age+of+Distributed+Systems" alt="Typing SVG" />

```text
╔══════════════════════════════════════════════════╗
║                                                  ║
║       S E N T I N E L G A T E   4 2 0            ║
║                                                  ║
║       API DEFENSE & TRAFFIC INTELLIGENCE          ║
║                                                  ║
║       [ MONITOR ] [ DETECT ] [ PROTECT ]          ║
║                                                  ║
╚══════════════════════════════════════════════════╝
```

[![Live Dashboard](https://img.shields.io/badge/LAUNCH-LIVE_DASHBOARD-00C853?style=for-the-badge&logo=render&logoColor=white)](https://api-rate-limiter-1-cw25.onrender.com/dashboard)
[![API Documentation](https://img.shields.io/badge/EXPLORE-API_DOCUMENTATION-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://api-rate-limiter-1-cw25.onrender.com/docs)

![Python](https://img.shields.io/badge/Python-3.14+-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Render](https://img.shields.io/badge/Cloud-Render-46E3B7?style=flat-square&logo=render)
![License](https://img.shields.io/badge/License-AGPL--3.0-blueviolet?style=flat-square)
![HTTP](https://img.shields.io/badge/HTTP-420-FF1744?style=flat-square)

![GitHub Stars](https://img.shields.io/github/stars/niranjanmore1/api-rate-limiter?style=flat-square&color=gold)
![GitHub Forks](https://img.shields.io/github/forks/niranjanmore1/api-rate-limiter?style=flat-square)
![Last Commit](https://img.shields.io/github/last-commit/niranjanmore1/api-rate-limiter?style=flat-square)
![Repo Size](https://img.shields.io/github/repo-size/niranjanmore1/api-rate-limiter?style=flat-square)
![Visitors](https://visitor-badge.laobi.icu/badge?page_id=niranjanmore1.api-rate-limiter)

### CONTROL THE TRAFFIC. PROTECT THE SYSTEM.

**Customized, extended and deployed by Niranjan Subhash More**

[Live Dashboard](https://api-rate-limiter-1-cw25.onrender.com/dashboard) •
[API Explorer](https://api-rate-limiter-1-cw25.onrender.com/docs) •
[Architecture](#-system-architecture) •
[Installation](#-quick-deployment) •
[Developer](#-developer)

</div>

---

## ⚡ Mission Brief

> **Every request has a cost. Every system has a limit.
> SentinelGate stands between legitimate traffic
> and uncontrolled resource consumption.**

SentinelGate 420 is an API traffic management and
security monitoring platform powered by FastAPI.

It combines configurable rate-limiting algorithms,
client fingerprinting, real-time traffic intelligence,
interactive request simulation, and security controls
into a unified monitoring environment.

Designed for backend engineering, cybersecurity
experimentation, distributed systems, and API
infrastructure research.

---

## 🌐 Live Command Center

<div align="center">

| Service | Access |
|:---|:---:|
| 🖥️ Security Dashboard | [**LAUNCH DASHBOARD**](https://api-rate-limiter-1-cw25.onrender.com/dashboard) |
| ⚡ Main Application | [**OPEN APPLICATION**](https://api-rate-limiter-1-cw25.onrender.com/) |
| 🔌 Swagger API | [**EXPLORE API**](https://api-rate-limiter-1-cw25.onrender.com/docs) |
| 📚 ReDoc | [**DOCUMENTATION**](https://api-rate-limiter-1-cw25.onrender.com/redoc) |
| 💚 System Health | [**HEALTH CHECK**](https://api-rate-limiter-1-cw25.onrender.com/health) |
| 📡 Traffic Statistics | [**LIVE STATISTICS**](https://api-rate-limiter-1-cw25.onrender.com/stats) |

</div>

> [!NOTE]
> Hosted on Render. Free-tier cold starts may cause
> a delay during the first request.

---

## 🎯 Capability Matrix

<div align="center">

| 3 | 3 | 13 | 3 |
|:---:|:---:|:---:|:---:|
| Rate Limiting Algorithms | Integration Methods | Core API Endpoints | Fingerprint Levels |

</div>

| Capability | Availability |
|---|:---:|
| Real-Time Traffic Monitoring | 🟢 Implemented |
| Sliding Window Algorithm | 🟢 Implemented |
| Token Bucket Algorithm | 🟢 Implemented |
| Fixed Window Algorithm | 🟢 Implemented |
| Client Fingerprinting | 🟢 Implemented |
| Redis Storage Support | 🟢 Implemented |
| In-Memory Fallback | 🟢 Implemented |
| Emergency Traffic Lockdown | 🟢 Implemented |
| IP Ban / Unban | 🟢 Implemented |
| Interactive Traffic Simulator | 🟢 Implemented |
| Circuit Breaker Support | 🟢 Implemented |
| CSV Analytics Export | 🟢 Implemented |
| Production JWT Authentication | 🟡 Planned |
| AI-Based Anomaly Detection | 🟡 Planned |
| Prometheus Integration | 🟡 Planned |
| Kubernetes Deployment | 🟡 Planned |

---

## 🖥️ Security Operations Dashboard

A unified interface for observing and experimenting
with API traffic behavior.

```text
┌────────────────────────────────────────────────────┐
│             SENTINELGATE COMMAND CENTER            │
├────────────┬────────────┬────────────┬─────────────┤
│ REQUESTS/S │ BLOCK RATE │ P99 LATENCY│ FAIL MODE   │
├────────────┴────────────┴────────────┴─────────────┤
│                                                    │
│                 TRAFFIC ANALYTICS                  │
│                                                    │
│      ▂ ▃ ▅ ▇ ▆ ▄ ▂ ▃ ▆ █ ▇ ▅ ▃ ▂ ▄ ▆ ▇ ▅        │
│                                                    │
├─────────────────────────┬──────────────────────────┤
│ ENDPOINT INTELLIGENCE   │ CLIENT INTELLIGENCE      │
│                         │                          │
│ /auth/login             │ Top Throttled Clients    │
│ /api/export             │ IP Ban / Unban           │
│ /public/products        │ Client Identification    │
├─────────────────────────┴──────────────────────────┤
│ LIVE REQUEST LOGS | STATUS CODES | CSV EXPORT      │
├────────────────────────────────────────────────────┤
│ TRAFFIC SIMULATOR | REQUEST TESTER | LOCKDOWN       │
└────────────────────────────────────────────────────┘
```

*Conceptual representation of the implemented dashboard.*

### 📡 Traffic Intelligence

- Live requests per second
- Total and allowed requests
- HTTP 420 rejection statistics
- Peak request throughput
- HTTP status code distribution
- Real-time traffic visualization
- 1-minute, 15-minute and 1-hour chart windows

### 📈 Performance Intelligence

- Average response latency
- Median response latency
- P95 and P99 response times
- Maximum response time
- Endpoint-specific performance analytics
- Retry-After header monitoring

### 🔐 Security Controls

- Emergency API traffic lockdown
- Client IP banning and unbanning
- Configurable rejection alerts
- Active rate-limiting rules
- Fail-open and fail-closed visibility
- Recent request inspection

### 🧪 Interactive Testing

- Built-in traffic simulator
- Configurable request count
- Configurable request delay
- GET and POST request testing
- Client identification experiments
- CSV request history export

---

## 🏗️ System Architecture

```mermaid
flowchart TD

    U["🌐 Client Applications"] --> API["⚡ FastAPI Gateway"]

    API --> M["📡 Monitoring Middleware"]
    M --> FP["🔍 Client Fingerprinting"]

    FP --> RL["🛡️ Rate Limiter Engine"]

    RL --> SW["Sliding Window"]
    RL --> TB["Token Bucket"]
    RL --> FW["Fixed Window"]

    SW --> S["Storage Layer"]
    TB --> S
    FW --> S

    S --> R["Redis"]
    S --> IM["In-Memory Fallback"]

    RL --> D{"Request Allowed?"}

    D -->|Yes| E["API Endpoint"]
    D -->|No| B["HTTP 420"]

    E --> T["Traffic Analytics"]
    B --> T

    T --> DASH["🖥️ SentinelGate Dashboard"]

    DASH --> CTRL["Security Controls"]
    CTRL --> M

    style API fill:#009688,color:#fff
    style RL fill:#0d47a1,color:#fff
    style B fill:#b71c1c,color:#fff
    style DASH fill:#111827,color:#00e5ff
    style R fill:#dc382d,color:#fff
```

---

## 🔄 Request Processing Lifecycle

```mermaid
sequenceDiagram

    participant C as Client
    participant A as FastAPI
    participant F as Fingerprinting
    participant L as Rate Limiter
    participant S as Storage
    participant D as Dashboard

    C->>A: HTTP Request
    A->>F: Identify Client
    F->>L: Client Fingerprint
    L->>S: Check Request Quota
    S-->>L: Current Limit State

    alt Within Allowed Limit
        L-->>A: Request Allowed
        A-->>C: HTTP 200
        A->>D: Record Allowed Request
    else Limit Exceeded
        L-->>A: Request Rejected
        A-->>C: HTTP 420 + Retry Information
        A->>D: Record Rejected Request
    end
```

---

## 🧠 Rate Limiting Engine

### 01 — Sliding Window

Tracks requests within a continuously moving
time window to provide granular traffic control.

### 02 — Token Bucket

Uses a replenishing token pool to support
controlled traffic bursts.

### 03 — Fixed Window

Counts requests within predefined time intervals
for straightforward quota enforcement.

| Algorithm | Primary Use Case |
|---|---|
| Sliding Window | Precise API throttling |
| Token Bucket | Controlled burst traffic |
| Fixed Window | Simple quota enforcement |

### Integration Patterns

```python
# Pattern 01: Global Middleware

app.add_middleware(limiter.middleware)
```

```python
# Pattern 02: Route Decorator

@app.get("/products")
@limiter.limit("100/minute")
async def products(request: Request):
    return {"products": []}
```

```python
# Pattern 03: Dependency Injection

@app.get(
    "/settings",
    dependencies=[Depends(RateLimitDep("30/minute"))],
)
async def settings():
    return {"status": "active"}
```

---

## 🛠️ Technology Arsenal

<div align="center">

<img src="https://skillicons.dev/icons?i=python,fastapi,redis,html,css,js,git,github,vscode&theme=dark" alt="Technology Stack" />

</div>

| Layer | Technology |
|---|---|
| Core Engine | Python |
| API Framework | FastAPI |
| ASGI Server | Uvicorn |
| Distributed Storage Support | Redis |
| Configuration | Pydantic |
| Frontend | HTML5, CSS3, JavaScript |
| Visualization | SVG |
| Testing | Pytest |
| Cloud Infrastructure | Render |
| Version Control | Git and GitHub |

---

## 📁 Repository Architecture

```text
SentinelGate-420/
│
├── examples/
│   ├── app.py                # API application
│   └── dashboard.py          # Live command center
│
├── src/
│   └── fastapi_420/
│       ├── algorithms/       # Throttling algorithms
│       ├── defense/          # Security mechanisms
│       ├── fingerprinting/   # Client identification
│       ├── storage/          # Redis and memory
│       ├── config.py         # System configuration
│       ├── dependencies.py   # Dependency injection
│       ├── exceptions.py     # Error handling
│       ├── limiter.py        # Core limiting engine
│       ├── middleware.py     # Request interception
│       └── types.py          # Type definitions
│
├── tests/                    # Automated tests
├── learn/                    # Technical learning docs
├── pyproject.toml            # Package configuration
├── LICENSE                   # AGPL-3.0
└── README.md                 # Project documentation
```

---

## 🚀 Quick Deployment

### Prerequisites

- Python 3.14+
- Git
- pip
- Redis (optional)

### 01 — Clone Repository

```bash
git clone https://github.com/niranjanmore1/api-rate-limiter.git

cd api-rate-limiter
```

### 02 — Create Virtual Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 03 — Install Dependencies

```bash
python -m pip install --upgrade pip

pip install .

pip install uvicorn
```

Optional Redis support:

```bash
pip install ".[redis]"
```

### 04 — Initialize Command Center

```bash
python -m uvicorn examples.dashboard:app --host 127.0.0.1 --port 8000
```

### 05 — Access Dashboard

```text
http://localhost:8000/dashboard
```

> [!TIP]
> The dashboard application imports the core API.
> You do not need to run both applications separately.

---

## ⚙️ Execution Modes

<details>
<summary><b>🖥️ Full Dashboard Mode</b></summary>

```bash
python -m uvicorn examples.dashboard:app --port 8000
```

Includes the API, monitoring dashboard,
traffic simulator and security controls.

</details>

<details>
<summary><b>🔌 API-Only Mode</b></summary>

```bash
python -m uvicorn examples.app:app --port 8000
```

Access Swagger at:

http://localhost:8000/docs

</details>

<details>
<summary><b>🛠️ Development Mode</b></summary>

```bash
python -m uvicorn examples.dashboard:app --reload --port 8000
```

Automatically reloads the application when
source files change.

</details>

<details>
<summary><b>🔴 Redis-Enabled Mode</b></summary>

Install Redis dependencies:

```bash
pip install ".[redis]"
```

Windows PowerShell:

```powershell
$env:REDIS_URL="redis://localhost:6379/0"
```

Linux / macOS:

```bash
export REDIS_URL="redis://localhost:6379/0"
```

Start the application after starting Redis:

```bash
python -m uvicorn examples.dashboard:app --port 8000
```

</details>

---

## 🔌 API Security Policies

| Method | Endpoint | Rate Limit |
|:---:|---|---|
| POST | `/auth/login` | 3/minute · 10/hour |
| POST | `/auth/register` | 2/minute · 5/hour |
| POST | `/auth/forgot-password` | 2/minute · 5/hour |
| GET | `/public/products` | 100/minute |
| GET | `/public/search` | 50/minute |
| GET | `/api/me` | 60/minute · 500/hour |
| GET | `/api/dashboard` | 60/minute · 500/hour |
| POST | `/api/upload` | 10/minute |
| GET | `/api/export` | 5/minute |
| GET | `/api/settings` | 30/minute |
| GET | `/admin/users` | Unrestricted demo |
| GET | `/admin/stats` | Unrestricted demo |
| GET | `/health` | Health monitoring |

### Dashboard Infrastructure

| Method | Endpoint | Purpose |
|:---:|---|---|
| GET | `/dashboard` | Graphical interface |
| GET | `/stats` | Traffic telemetry |
| POST | `/control` | Dashboard controls |
| GET | `/docs` | Swagger UI |
| GET | `/redoc` | API reference |

---

## 🧪 Security Testing Lab

Run these tests against your local instance.

### Test Authentication Endpoint

```powershell
curl.exe -X POST "http://localhost:8000/auth/login?username=test&password=test"
```

### Test Rate Limit Enforcement

```powershell
1..10 | ForEach-Object {
    curl.exe -s -o NUL -w "%{http_code}`n" "http://localhost:8000/api/export"
}
```

Expected behavior with a fresh quota and healthy
rate-limiting storage:

```text
200
200
200
200
200
420
420
420
420
420
```

### Check System Health

```powershell
curl.exe http://localhost:8000/health
```

Example healthy response:

```json
{
  "status": "healthy",
  "limiter_initialized": true,
  "storage_healthy": true
}
```

### Run Automated Tests

```bash
pip install pytest pytest-asyncio httpx

python -m pytest tests/ -v
```

---

## ☁️ Cloud Infrastructure

<div align="center">

[![Deploy on Render](https://img.shields.io/badge/HOSTED_ON-RENDER-46E3B7?style=for-the-badge&logo=render&logoColor=black)](https://api-rate-limiter-1-cw25.onrender.com/dashboard)

</div>

```mermaid
flowchart LR

    DEV["Developer"] --> GH["GitHub Repository"]
    GH --> BUILD["Render Build"]
    BUILD --> ASGI["Uvicorn Server"]
    ASGI --> FAST["FastAPI"]
    FAST --> DASH["Live Dashboard"]
    FAST --> REDIS["Redis / Memory"]
    USER["Internet Client"] --> FAST

    style GH fill:#24292e,color:#fff
    style BUILD fill:#46e3b7,color:#000
    style DASH fill:#111827,color:#00e5ff
```

### Render Configuration

| Parameter | Configuration |
|---|---|
| Service Type | Web Service |
| Runtime | Python |
| Branch | main |
| Root Directory | Repository root |
| Health Check Path | `/health` |

**Build Command**

```bash
pip install . && pip install uvicorn
```

**Start Command**

```bash
uvicorn examples.dashboard:app --host 0.0.0.0 --port $PORT
```

**Environment Variables**

| Variable | Purpose |
|---|---|
| `REDIS_URL` | Optional Redis connection |
| `PORT` | Assigned automatically by Render |

---

## 🎓 Engineering Domains

```text
API SECURITY          ████████████████████
BACKEND ENGINEERING   ████████████████████
TRAFFIC ANALYTICS     ████████████████████
DISTRIBUTED SYSTEMS   ████████████████
CLOUD COMPUTING       ████████████████
SYSTEM OBSERVABILITY  ████████████████
```

*Illustrative project focus areas, not measured scores.*

### Applications

- API Gateway Protection
- Microservice Traffic Management
- Backend Infrastructure Research
- API Resource Optimization
- Security Operations Demonstrations
- Cloud Monitoring
- Request Throttling
- Cybersecurity Education

---

## 📚 Engineering Knowledge Base

| Module | Topic |
|---|---|
| [00 — Overview](learn/00-OVERVIEW.md) | System fundamentals |
| [01 — Concepts](learn/01-CONCEPTS.md) | Security theory |
| [02 — Architecture](learn/02-ARCHITECTURE.md) | System design |
| [03 — Implementation](learn/03-IMPLEMENTATION.md) | Code walkthrough |
| [04 — Challenges](learn/04-CHALLENGES.md) | Engineering exercises |

---

## 🛰️ Development Roadmap

### Phase I — Core Infrastructure

- [x] FastAPI backend
- [x] Rate-limiting algorithms
- [x] Client fingerprinting
- [x] Redis support
- [x] Memory fallback

### Phase II — Traffic Intelligence

- [x] Real-time monitoring dashboard
- [x] Request simulator
- [x] Endpoint analytics
- [x] Latency monitoring
- [x] CSV export
- [x] Cloud deployment configuration

### Phase III — Security Hardening

- [ ] Production JWT authentication
- [ ] Role-based access control
- [ ] Secure dashboard administration
- [ ] Persistent audit logs
- [ ] Automated security alerts

### Phase IV — Intelligent Defense

- [ ] Machine learning anomaly detection
- [ ] Adaptive rate limiting
- [ ] Geo-IP intelligence
- [ ] Prometheus and Grafana integration
- [ ] Docker and Kubernetes orchestration
- [ ] Distributed threat intelligence

---

## ⚠️ Security Advisory

> [!WARNING]
> SentinelGate 420 is currently an educational and
> engineering demonstration platform.

The example authentication endpoints return
simulated responses rather than genuine JWT tokens.

Dashboard administration, traffic lockdown,
client banning and traffic telemetry require
authentication and authorization before production use.

Do not expose sensitive traffic information,
real user credentials or unrestricted administrative
controls in a production environment.

---

## 🤝 Contributing

Contributions, improvements and engineering
discussions are welcome.

```bash
git checkout -b feature/your-feature

git add .

git commit -m "Add new feature"

git push origin feature/your-feature
```

Open a pull request describing your changes.

---

## 👨‍💻 Developer

<div align="center">

<img src="https://github.com/niranjanmore1.png" width="130" alt="Niranjan Subhash More" />

# Niranjan Subhash More

### AI & Data Science | Backend Engineering | HPC | Cloud Infrastructure

[![GitHub](https://img.shields.io/badge/GitHub-niranjanmore1-181717?style=for-the-badge&logo=github)](https://github.com/niranjanmore1)
[![Email](https://img.shields.io/badge/Email-Contact_Me-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:niranjanmore748@gmail.com)

**Engineering Interests**

`Artificial Intelligence` · `High Performance Computing`

`Distributed Systems` · `Cloud Computing`

`Backend Engineering` · `Cybersecurity`

<img src="https://github-readme-stats.vercel.app/api?username=niranjanmore1&show_icons=true&theme=tokyonight&hide_border=true" alt="GitHub Statistics" />

<img src="https://github-readme-streak-stats.herokuapp.com/?user=niranjanmore1&theme=tokyonight&hide_border=true" alt="GitHub Streak" />

</div>

---

## 🙏 Open-Source Acknowledgements

SentinelGate 420 is a customized, rebranded and
cloud-deployed derivative of the fastapi-420
open-source project.

- [Original Cybersecurity Project](https://github.com/CarterPerez-dev/Cybersecurity-Projects/tree/main/PROJECTS/advanced/api-rate-limiter)
- [Original fastapi-420 Package](https://pypi.org/project/fastapi-420/)
- [FastAPI Framework](https://fastapi.tiangolo.com/)
- [Redis](https://redis.io/)

Original copyright and attribution notices
remain applicable to upstream code.

---

## 📜 License

<div align="center">

[![AGPL-3.0](https://img.shields.io/badge/LICENSE-AGPL_3.0-8A2BE2?style=for-the-badge)](https://www.gnu.org/licenses/agpl-3.0.html)

</div>

Distributed under the GNU Affero General Public
License v3.0.

Copyright © 2026 Niranjan Subhash More
for original modifications and contributions.

Original upstream copyright remains with
its respective copyright holders.

See [LICENSE](LICENSE) for full terms.

---

<div align="center">

# 🛡️ SENTINELGATE 420

### M O N I T O R  •  C O N T R O L  •  P R O T E C T

```text
> SYSTEM INITIALIZED
> RATE LIMITING ENGINE READY
> TRAFFIC MONITORING ENABLED
> SECURITY DASHBOARD AVAILABLE
> SENTINELGATE STANDING BY...
```

[![Launch](https://img.shields.io/badge/ENTER_COMMAND_CENTER-00E5FF?style=for-the-badge&logo=fastapi&logoColor=black)](https://api-rate-limiter-1-cw25.onrender.com/dashboard)

**Customized and deployed by Niranjan Subhash More**

⭐ Star the repository to support the project.

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B0F19,50:009688,100:00E5FF&height=120&section=footer" alt="Footer" />

</div>
