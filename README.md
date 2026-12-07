# FinTrack — Personal Finance & Expense Management System

![Python](https://img.shields.io/badge/Python-3.13-blue) ![Django](https://img.shields.io/badge/Django-5.2-green) ![React](https://img.shields.io/badge/React-19-blue) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue) ![Docker](https://img.shields.io/badge/Docker-Compose-blue) ![Status](https://img.shields.io/badge/Local%20deployment-completed-green)

FinTrack is a full-stack personal finance web application that helps users record income and expenses, manage monthly budgets, and understand their spending through a financial dashboard. It uses React for the user interface, Django REST Framework for business logic and APIs, and PostgreSQL for persistent storage.

**Project status:** Full-stack implementation and local Docker deployment completed. AWS EC2 deployment is planned and documented, but not yet live.

**Repository:** [VijayThotireddy/FinTrack](https://github.com/VijayThotireddy/FinTrack)

## Table of contents

- [Overview](#overview)
- [Features](#features)
- [Application screenshots](#application-screenshots)
- [Technology stack](#technology-stack)
- [System architecture](#system-architecture)
- [How FinTrack works](#how-fintrack-works)
- [Project structure](#project-structure)
- [Database design](#database-design)
- [Quick start with Docker](#quick-start-with-docker)
- [Manual development setup](#manual-development-setup)
- [Using the application](#using-the-application)
- [REST API reference](#rest-api-reference)
- [Testing](#testing)
- [Security](#security)
- [Deployment](#deployment)
- [Troubleshooting](#troubleshooting)
- [Challenges and lessons learned](#challenges-and-lessons-learned)
- [Limitations and future enhancements](#limitations-and-future-enhancements)
- [Contributing](#contributing)
- [Author](#author)

## Overview

### Problem statement

Managing money through paper notebooks or disconnected spreadsheets can make it difficult to track expenses, calculate monthly balances and identify spending patterns. FinTrack brings these tasks into one web application.

### Proposed solution

Users create an account, enter income and expenses, select a month and year, and view totals and category-wise spending. A monthly budget helps users see how much of their planned spending limit remains.

For example, if a user earns ₹10,000, spends ₹6,000 and sets a budget of ₹8,000, FinTrack displays a monthly balance of ₹4,000, remaining budget of ₹2,000 and budget utilization of 75%.

### Project highlights for recruiters

- End-to-end full-stack implementation with a REST API and a React single-page application.
- JWT authentication, automatic access-token refresh and user-specific data isolation.
- Relational database design with foreign keys, decimal monetary fields, indexes and integrity constraints.
- Server-side filtering, searching, ordering and monthly financial aggregation.
- 40 backend automated test methods covering accounts, transactions, budgets and summaries.
- Three-service Docker Compose architecture with Gunicorn, Nginx, PostgreSQL health checks and persistent volumes.
- Interactive OpenAPI/Swagger documentation and a documented AWS EC2 deployment plan.

## Features

| Module | Functionality |
| --- | --- |
| Accounts | Registration, login, logout, current-user profile and token refresh |
| Transactions | Create, read, update and delete income and expense records |
| Filters | Month, year, category, type and search in the UI; date range and ordering also available through the API |
| Monthly budgets | Set or update one budget per user per month and year |
| Financial summary | Income, expenses, monthly balance, remaining budget and utilization |
| Visualization | Category-wise expense pie chart and budget progress indicator |
| Authentication | Protected frontend routes and authenticated backend endpoints |
| Administration | Django admin interface for authorized administrators |
| API documentation | Swagger UI and OpenAPI schema |

## Application screenshots

Screenshots are stored in [`documentation/Screenshots/`](documentation/Screenshots/). These demonstrate local execution, not an AWS-hosted deployment.

### Financial dashboard

![FinTrack dashboard](documentation/Screenshots/03_dashboard.png)

### Transaction management

![Transaction history](documentation/Screenshots/05_transaction_history.png)

### Monthly budget and expense chart

![Monthly budget](documentation/Screenshots/06_monthly_budget.png)

![Category-wise expense chart](documentation/Screenshots/07_expense_chart.png)

### Docker deployment

![Docker containers](documentation/Screenshots/11_docker_containers.png)

### More screenshots

| Screenshot | Link |
| --- | --- |
| Registration | [01_register](documentation/Screenshots/01_register.png) |
| Login | [02_login](documentation/Screenshots/02_login.png) |
| Add transaction | [04_addtransaction](documentation/Screenshots/04_addtransaction.png) |
| Swagger API | [08_swagger_api](documentation/Screenshots/08_swagger_api.png) |
| Django admin | [09_Django_admin](documentation/Screenshots/09_Django_admin.png) |
| Backend tests | [10_tests](documentation/Screenshots/10_tests.png) |
| Docker images | [12_docker_images](documentation/Screenshots/12_docker_images.png) |
| Docker Desktop | [13_docker_desktop](documentation/Screenshots/13_docker_desktop.png) |
| Dockerized application | [14_docker_application](documentation/Screenshots/14_docker_application.png) |
| Tests inside Docker | [15_docker_backend_testing](documentation/Screenshots/15_docker_backend_testing.png) |

## Technology stack

| Layer | Technologies | Purpose |
| --- | --- | --- |
| Frontend | React, JavaScript, Vite | Interactive single-page application |
| Styling | HTML, CSS, Tailwind CSS | Responsive user interface |
| Routing | React Router | Client-side navigation and protected routes |
| API client | Axios | HTTP requests and JWT refresh handling |
| Charts | Recharts | Category-wise expense visualization |
| Backend | Python 3.13, Django 5.2 | Business logic and web framework |
| REST API | Django REST Framework, django-filter | Serialization, permissions, CRUD and filters |
| Database | PostgreSQL 16, Django ORM, psycopg | Relational persistence |
| Authentication | SimpleJWT | Access and refresh tokens |
| API schema | drf-spectacular | OpenAPI and Swagger UI |
| Application server | Gunicorn | WSGI execution |
| Web server | Nginx | Static frontend serving and reverse proxy |
| Containerization | Docker, Docker Compose | Repeatable local deployment |
| Version control | Git, GitHub | Source code management |
| Cloud (planned) | AWS EC2 | Future public hosting |

Exact dependency versions are recorded in `backend/requirements.txt` and `frontend/package-lock.json`.

## System architecture

```mermaid
flowchart TD
    U[User browser] -->|HTTP localhost:8080| N
    subgraph Docker Compose network
        N[Nginx / React frontend :80]
        N -->|/api/ and /admin/| B[Gunicorn / Django REST Framework :8000]
        B -->|Django ORM| D[(PostgreSQL :5432)]
        D --- V[(fintrack_pgdata volume)]
        B --> S[Shared static files volume]
        S --> N
    end
```

Only the frontend port is published to the host by default. Backend and database communication happens through the internal Compose network. Nginx serves the compiled React application, routes API/admin traffic to Django, and serves collected Django static assets. PostgreSQL data is stored in a named volume.

## How FinTrack works

Think of the frontend as a money notebook, the backend as a teacher checking the entries, and the database as a cupboard storing the notebook safely.

1. A user registers and logs in through React.
2. Django validates the credentials and returns JWT access and refresh tokens.
3. Axios sends the access token in the `Authorization: Bearer <token>` header on protected requests.
4. Django verifies authentication, validates the input and assigns the record to the authenticated user.
5. Django ORM saves or retrieves records from PostgreSQL.
6. The API calculates monthly totals and returns JSON.
7. React renders the summary cards, transaction table, budget indicator and expense chart.
8. When an access token expires, the Axios interceptor attempts refresh and retries the original request once. If refresh fails, the user is redirected to login.

### Financial calculations

```text
Monthly balance = Total monthly income - Total monthly expenses
Remaining budget = Monthly budget - Total monthly expenses
Budget utilization (%) = (Total monthly expenses / Monthly budget) × 100
Over budget = Total monthly expenses > Monthly budget
```

Without a budget, budget-related amounts and utilization are returned as null. The balance is for the selected month, not a bank account's lifetime balance. Transaction list category/type/search filters do not change the monthly summary calculation.

## Project structure

```text
FinTrack/
├── backend/
│   ├── accounts/          # Registration and user profile
│   ├── transactions/      # Transaction model, CRUD, filters, summaries
│   ├── budgets/           # Budget model, CRUD and validation
│   ├── config/            # Django settings, URLs and WSGI
│   ├── manage.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/    # Forms, table, budget, chart, navbar
│   │   ├── context/       # Authentication state
│   │   ├── pages/         # Login, Register, Dashboard
│   │   ├── services/      # Axios API client and token refresh
│   │   ├── App.jsx        # Routes
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── package-lock.json
│   ├── vite.config.js
│   └── Dockerfile
├── nginx/
│   └── default.conf       # Frontend and API reverse proxy
├── documentation/
│   └── Screenshots/
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## Database design

```mermaid
erDiagram
    USER ||--o{ TRANSACTION : owns
    USER ||--o{ BUDGET : sets
    USER {
        bigint id PK
        string username
        string email
        string password_hash
    }
    TRANSACTION {
        bigint id PK
        bigint user_id FK
        string description
        decimal amount
        string type
        string category
        date date
        datetime created_at
    }
    BUDGET {
        bigint id PK
        bigint user_id FK
        decimal monthly_limit
        int month
        int year
        datetime created_at
    }
```

The diagram uses logical field names; Django's built-in User model stores its password hash in the `password` field. Both financial models use decimal fields with two decimal places. Transaction amounts and budget limits must be positive; transaction types are restricted to income or expense. A unique constraint prevents multiple budgets for the same user, month and year. User/date indexing helps transaction retrieval, and deleting a user cascades to their financial records.

## Quick start with Docker

**Recommended for students, reviewers and recruiters.** No separate Python, Node.js or PostgreSQL installation is needed.

### 1. Install prerequisites

- [Git](https://git-scm.com/downloads)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) for Windows/macOS, or Docker Engine with the Compose plugin on Linux.
- Internet access for the first dependency/image downloads.

Start Docker and verify:

```sh
git --version
docker --version
docker compose version
docker info
```

### 2. Clone the repository

```sh
git clone https://github.com/VijayThotireddy/FinTrack.git
cd FinTrack
```

### 3. Create a local environment file

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Generate a random Django secret using Docker:

```sh
docker run --rm python:3.13-slim python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Open `.env` in a text editor. Use the following settings, replacing the secret and database password placeholders with your own values:

```dotenv
DEBUG=False
SECRET_KEY=replace-with-generated-secret
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=fintrack_db
DB_USER=fintrack_user
DB_PASSWORD=replace-with-a-strong-local-password
DB_HOST=db
DB_PORT=5432
APP_BIND_ADDRESS=127.0.0.1
APP_PORT=8080
CSRF_TRUSTED_ORIGINS=http://localhost:8080,http://127.0.0.1:8080
```

Keep `.env` private. The database credentials initialize a new PostgreSQL volume; if the named volume already exists, use its existing credentials or a separate intentionally configured volume. Do not delete an existing volume merely to change credentials.

### 4. Build and run

```sh
docker compose config --quiet
docker compose up -d --build
docker compose ps
```

The first build downloads base images and dependencies and may take several minutes. Django migrations and static collection run automatically before Gunicorn starts. Wait until the database is healthy and all three services are running.

### 5. Open the application

| Page | URL |
| --- | --- |
| Application | http://localhost:8080/ |
| Register | http://localhost:8080/register |
| Login | http://localhost:8080/login |
| Dashboard | http://localhost:8080/dashboard |
| Swagger UI | http://localhost:8080/api/docs/ |
| OpenAPI schema | http://localhost:8080/api/schema/ |
| Django admin | http://localhost:8080/admin/ |

Create your own account using Register, then log in. No shared demo credentials are required.

### 6. Optional: create an admin account

```sh
docker compose exec backend python manage.py createsuperuser
```

Use these separate administrator credentials at `/admin/`.

### 7. Stop, restart or update

```sh
# Stop without deleting containers
docker compose stop
# Resume
docker compose up -d
# Stop and remove containers/network, preserving named volumes
docker compose down
# After reviewing repository changes
git pull
docker compose up -d --build
```

**Warning:** `docker compose down -v` can permanently remove the PostgreSQL volume and stored records. Do not use it for routine shutdown. The fixed volume name `fintrack_pgdata` may be shared by multiple local checkouts; use a distinct volume name if you need isolated copies.

## Manual development setup

Use this option to edit frontend/backend code with live reload. Commands below assume a fresh checkout and a dedicated development database. Stop the Compose application first if using its database volume elsewhere; never run two PostgreSQL servers against the same data volume.

### 1. Prerequisites

Install Python 3.13, Node.js 24 (with npm), Git and Docker for the development database, or an equivalent local PostgreSQL 16 server.

```sh
git clone https://github.com/VijayThotireddy/FinTrack.git
cd FinTrack
```

### 2. Start a development PostgreSQL container

```sh
docker run -d --name fintrack-dev-db -e POSTGRES_DB=fintrack_db -e POSTGRES_USER=fintrack_user -e POSTGRES_PASSWORD=fintrack_local_dev_password -p 127.0.0.1:5433:5432 -v fintrack_dev_pgdata:/var/lib/postgresql/data postgres:16
```

The password above is a local-only example. Change it and the corresponding `.env` value if desired. On subsequent runs use `docker start fintrack-dev-db` instead of creating another container.

Copy `.env.example` to `.env` as described above and set:

```dotenv
DEBUG=True
SECRET_KEY=replace-with-a-generated-secret
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=fintrack_db
DB_USER=fintrack_user
DB_PASSWORD=fintrack_local_dev_password
DB_HOST=127.0.0.1
DB_PORT=5433
APP_BIND_ADDRESS=127.0.0.1
APP_PORT=8080
CSRF_TRUSTED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

Use the secret-generation command in the Docker setup section, or run `python -c "import secrets; print(secrets.token_urlsafe(48))"` locally. If you already use a local PostgreSQL server, create the database/user there and adjust the host, port and password accordingly.

### 3. Backend — terminal 1

Windows PowerShell:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py check
python manage.py runserver
```

If PowerShell blocks activation, invoke `.\.venv\Scripts\python.exe` directly for the pip and manage.py commands. Linux/macOS users can run:

```bash
cd backend
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py check
python manage.py runserver
```

Backend: http://127.0.0.1:8000/ (API docs at `/api/docs/`).

### 4. Frontend — terminal 2

From the repository root in a separate terminal:

```sh
cd frontend
npm ci
npm run dev
```

Open http://localhost:5173/. Vite proxies `/api/` to `http://127.0.0.1:8000`, so the frontend uses the same relative API paths as the Docker deployment.

### 5. Stop development

Press Ctrl+C in both server terminals, then run `docker stop fintrack-dev-db` if using the development database container. This preserves its data.

## Using the application

1. Register with a unique username, email and valid password.
2. Log in with your username and password.
3. Select a month and year from the dashboard.
4. Add an income transaction (for example, Salary, ₹10000).
5. Add an expense transaction (for example, Food, ₹500).
6. Set a monthly budget (for example, ₹8000).
7. Review the summary cards, budget usage and category-wise chart.
8. Search, filter, edit or delete transactions using the transaction table.
9. Log out when finished.

Make sure the transaction date falls within the selected dashboard month to see it in that month's list and totals.

## REST API reference

Base URL for Docker: `http://localhost:8080/api/`.

| Method | Endpoint (relative to `/api/`) | Purpose | Authentication |
| --- | --- | --- | --- |
| POST | `register/` | Register a user | Public |
| POST | `token/` | Obtain access/refresh tokens | Public |
| POST | `token/refresh/` | Obtain a new access token | Refresh token in body |
| GET | `profile/` | View own profile | JWT |
| GET, POST | `transactions/` | List or create transactions | JWT |
| GET, PUT, PATCH, DELETE | `transactions/{id}/` | Retrieve, edit or delete a transaction | JWT |
| GET, POST | `budgets/` | List or create budgets | JWT |
| GET, PUT, PATCH, DELETE | `budgets/{id}/` | Retrieve, edit or delete a budget | JWT |
| GET | `summary/?month=12&year=2026` | Monthly financial summary | JWT |
| GET | `schema/` | OpenAPI schema | See Swagger/schema configuration |
| GET | `docs/` | Swagger UI | See Swagger/schema configuration |

### Example: register

`POST /api/register/`

```json
{
  "username": "student_demo",
  "email": "student@example.com",
  "password": "ExampleOnly-Strong-947!",
  "confirm_password": "ExampleOnly-Strong-947!"
}
```

Use your own credentials. This is an example payload, not an existing account.

### Example: login

`POST /api/token/`

```json
{
  "username": "student_demo",
  "password": "ExampleOnly-Strong-947!"
}
```

Response contains `access` and `refresh`. For protected endpoints send `Authorization: Bearer <access_token>`. In Swagger UI, use **Authorize** with the access token according to the displayed Bearer authentication field.

### Example: create a transaction

`POST /api/transactions/`

```json
{
  "description": "Lunch",
  "amount": "150.00",
  "type": "expense",
  "category": "Food",
  "date": "2026-12-07"
}
```

### Example: create a budget

`POST /api/budgets/`

```json
{
  "monthly_limit": "8000.00",
  "month": 12,
  "year": 2026
}
```

### Example: filter and search

```text
GET /api/transactions/?month=12&year=2026&type=expense&category=Food
GET /api/transactions/?search=Lunch&ordering=-amount
GET /api/transactions/?start_date=2026-12-01&end_date=2026-12-31
GET /api/budgets/?month=12&year=2026
```

Common response codes: `200` success, `201` created, `204` deleted, `400` invalid input, `401` missing/invalid authentication and `404` record not found or outside the authenticated user's queryset. Use Swagger for the complete schemas and live requests.

## Testing

The repository contains 40 automated backend test methods:

| Test suite | Count | Coverage |
| --- | ---: | --- |
| Accounts | 10 | Registration, duplicate credentials, password validation, login, profile, refresh |
| Transactions and summaries | 21 | CRUD, ownership, validation, search, filters, calculations, empty month |
| Budgets | 9 | CRUD, duplicate monthly budgets, limits, permissions |
| Total | 40 | Backend API behavior |

Run tests in the Docker environment:

```sh
docker compose exec backend python manage.py check
docker compose exec backend python manage.py test
```

Or run `python manage.py test` from the backend directory using the activated virtual environment and running development database. Django creates a test database; its configured PostgreSQL user needs permission to create databases.

Frontend checks (from `frontend/` with dependencies installed):

```sh
npm run lint
npm run build
```

Manual integration checks: registration/login, create/update/delete a transaction, filter by month, verify budget calculations, check user isolation with a second account, restart containers and verify persistence. See [local test evidence](documentation/Screenshots/15_docker_backend_testing.png). Test counts describe repository methods, not a guarantee of future runs passing.

## Security

- Django password hashing and password validators are used during registration.
- JWT access tokens expire after 30 minutes; refresh tokens expire after 7 days.
- Protected API endpoints require authentication; user-specific querysets prevent access to other users' records.
- Tokens are stored in browser `sessionStorage`; logout clears them locally. This is not server-side token revocation, and JavaScript-accessible storage remains vulnerable to XSS.
- Serializers and database constraints validate financial values and prevent duplicate monthly budgets.
- `.env`, private keys and generated dependencies are excluded from Git.
- Docker publishes only the local frontend port by default. The database and backend are not directly exposed.

Before public hosting, configure HTTPS, secure Django proxy settings, production host/origin settings, secret management, monitoring, backups and additional protections such as rate limiting. Do not use real financial data in a public demonstration until these controls are reviewed.

## Deployment

### Completed: local Docker deployment

React is built in a Node image and served by Nginx in a smaller runtime image. Gunicorn runs Django with two workers. PostgreSQL uses a persistent named volume and a health check. Compose waits for the database health check before starting the backend.

### Planned: AWS EC2

```mermaid
flowchart LR
    I[Internet user] -->|HTTPS| P[EC2 public reverse proxy / TLS]
    subgraph EC2 Linux instance
        P --> N[Compose Nginx / React]
        N --> B[Gunicorn / Django]
        B --> D[(PostgreSQL volume on EBS)]
    end
```

Proposed deployment procedure:

1. Create an AWS account, configure billing alerts, and review expected instance/storage/network costs.
2. Launch a Linux EC2 instance with sufficient RAM and storage for Docker builds; configure SSH key access.
3. Restrict inbound SSH (22) to your own IP. Open web ports 80/443 only as required; do not expose 5432 or 8000.
4. Install Docker Engine, Compose and Git on the instance.
5. Clone this repository and create a new `.env` with a strong secret, database credentials, `DEBUG=False`, production hostname and HTTPS trusted origins.
6. Keep Compose bound to loopback if using a host-level TLS reverse proxy, and build/start with `docker compose up -d --build`.
7. Configure DNS, HTTPS certificates, and a reverse proxy forwarding to the Compose frontend. Update the inner Nginx and Django configuration so the trusted original HTTPS scheme is preserved through both proxies; configure secure cookies and HTTPS protections after verification.
8. Verify migrations, logs, registration, login, transactions, budget calculations, static assets, tests, and persistence. Configure backups, patching, certificate renewal and monitoring.
9. Add the verified live URL and deployment screenshots to this README only after successful deployment.

AWS EC2 deployment has not yet been performed. No public demo URL is currently claimed. For cloud setup references see [AWS EC2 documentation](https://docs.aws.amazon.com/ec2/) and [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/).

## Troubleshooting

| Problem | What to check |
| --- | --- |
| Docker engine unavailable | Start Docker Desktop, wait for the engine, run `docker info` |
| Base image download / DNS failure | Check internet/DNS, restart Docker if necessary, try individual `docker pull` commands for Python, Node and Nginx |
| Port 8080 already occupied | Set an unused `APP_PORT` in `.env` and update `CSRF_TRUSTED_ORIGINS` accordingly |
| PostgreSQL connection refused | Check container health, credentials and host/port; use `db:5432` within Compose, host port 5433 for the manual example |
| Password authentication failure after changing `.env` | Existing volumes retain initialized DB credentials; use matching credentials or safely migrate/rotate them |
| Nginx 502 Bad Gateway | Check backend startup/migration logs and confirm Gunicorn is running |
| 400 DisallowedHost | Ensure hostname/IP is present in `ALLOWED_HOSTS` |
| 401 Unauthorized | Log in again or obtain a fresh token; verify Bearer header in API clients |
| Transactions not visible | Check selected month/year, transaction date, filters and current account |
| Missing admin styles | Check `collectstatic` output, shared static volume and Nginx `/static/` alias |
| Data missing after restart | Check the database volume and credentials; avoid `down -v` |

Useful diagnostic commands:

```sh
docker compose ps
docker compose logs --tail 50 backend
docker compose logs --tail 50 frontend
docker compose logs --tail 50 db
docker compose exec db pg_isready -U fintrack_user -d fintrack_db
```

Adjust the database user/name in the last command if you chose different values. Never post logs containing credentials or tokens.

## Challenges and lessons learned

| Challenge | Resolution / lesson |
| --- | --- |
| Local PostgreSQL port conflict | Used host port 5433 during manual development |
| Expiring JWT tokens | Implemented an Axios refresh interceptor with a shared refresh promise to avoid redundant refresh requests |
| User data isolation | Filtered querysets by the authenticated user and assigned record ownership on the backend |
| Duplicate budgets | Combined serializer validation, a database unique constraint and atomic writes |
| Financial precision | Used decimal monetary values rather than floating-point arithmetic for server calculations |
| Docker Hub DNS failure | Downloaded base images individually and retried the build successfully |
| Screenshot Git staging | Used the exact case-sensitive `documentation/Screenshots` path |

## Limitations and future enhancements

FinTrack is an educational personal finance application, not a banking integration or regulated financial service. Entries are manual and the UI displays Indian rupees. The current implementation uses a single PostgreSQL instance and does not include automatic bank synchronization, payment processing, recurring transactions, export, multi-currency conversion or a public cloud deployment.

Future work may include CSV/PDF exports, recurring expenses, custom categories, pagination, frontend automated tests, accessibility improvements, stronger production authentication controls, CI/CD and a monitored AWS deployment.

## Contributing

Students can clone the repository to learn from the architecture or fork it to experiment with changes. Before redistributing or reusing substantial code, check the repository's license or obtain permission from the author. No open-source license is asserted by this README.

Suggested contribution workflow:

```sh
git checkout -b feature/your-feature
# Make changes and run relevant tests
git add path/to/changed-file
git commit -m "Describe your change"
git push -u origin feature/your-feature
```

Open a pull request from your fork or authorized branch. Never commit `.env`, personal financial data, tokens or private keys.

## Learning resources

- [React documentation](https://react.dev/learn)
- [Django documentation](https://docs.djangoproject.com/en/5.2/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [PostgreSQL documentation](https://www.postgresql.org/docs/16/)
- [Docker Compose documentation](https://docs.docker.com/compose/)
- [Nginx documentation](https://nginx.org/en/docs/)

## Author

**Vijay Thotireddy** — Student full-stack portfolio project.

GitHub: [VijayThotireddy](https://github.com/VijayThotireddy)

If this repository helps you understand full-stack development, feel free to star it on GitHub.
