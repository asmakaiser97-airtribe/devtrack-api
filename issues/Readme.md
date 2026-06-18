# Issue Tracker API

A Django-based REST API for managing reporters and issues with different priority levels.

## Project Structure

```
Tracker/
├── config/               # Django project configuration
│   ├── settings.py      # Project settings
│   ├── urls.py          # Main URL routing
│   ├── wsgi.py
│   └── asgi.py
├── issues/              # Main app for managing reporters and issues
│   ├── models.py        # Data models (Reporter, Issue, CriticalIssue, LowPriorityIssue)
│   ├── views.py         # API view handlers
│   ├── urls.py          # App URL routing
│   ├── utils.py         # Utility functions (JSON read/write)
│   ├── reporters.json   # Reporter data storage
│   └── issues.json      # Issue data storage
├── manage.py            # Django management script
├── pyproject.toml       # Project dependencies (UV)
└── README.md            # This file
```

## Requirements

- **Python:** >=3.12
- **Package Manager:** [UV](https://github.com/astral-sh/uv) (fast Python package manager)
- **Framework:** Django >=6.0.6
- **Dependencies:** See `pyproject.toml`

## Setup Instructions

### 1. Clone/Navigate to Project
```bash
cd "Tracker"
```

### 2. Install UV (if not already installed)
```bash
pip install uv
```

### 3. Let UV Create and Setup the Virtual Environment
UV automatically creates and manages the virtual environment:
```bash
uv sync
```

Alternatively, you can manually create a virtual environment:
```bash
python -m venv .venv
```

### 4. Activate Virtual Environment (optional, UV handles this automatically)
**Windows (PowerShell):**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```

**Mac/Linux:**
```bash
source .venv/bin/activate
```

### 5. Run Migrations

Using UV:
```bash
uv run python manage.py migrate
```

Or if you've activated the virtual environment:
```bash
python manage.py migrate
```

### 6. Start Development Server

Using UV (recommended):
```bash
uv run python manage.py runserver
```

Or if you've activated the virtual environment:
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/`

---

## API Endpoints

### Base URL
```
http://localhost:8000/api/
```

### Reporters

#### 1. List All Reporters
- **Endpoint:** `GET /api/reporters/`
- **Description:** Retrieve all reporters
- **Response:** 
  ```json
  [
    {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com",
      "team": "Backend"
    }
  ]
  ```

#### 2. Get Reporter by ID
- **Endpoint:** `GET /api/reporters/?id=1`
- **Description:** Retrieve a specific reporter by ID
- **Query Parameters:**
  - `id` (required): Reporter ID
- **Response (Success - 200):**
  ```json
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "team": "Backend"
  }
  ```
- **Response (Not Found - 404):**
  ```json
  {"error": "Reporter not found"}
  ```

#### 3. Create Reporter
- **Endpoint:** `POST /api/reporters/`
- **Description:** Create a new reporter
- **Request Body:**
  ```json
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "team": "Backend"
  }
  ```
- **Response (Success - 201):**
  ```json
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "team": "Backend"
  }
  ```
- **Response (Validation Error - 400):**
  ```json
  {"error": "Invalid email"}
  ```

---

### Issues

#### 1. List All Issues
- **Endpoint:** `GET /api/issues/`
- **Description:** Retrieve all issues
- **Response:**
  ```json
  [
    {
      "id": 1,
      "title": "Login button not working",
      "description": "Users cannot click the login button",
      "status": "open",
      "priority": "critical",
      "reporter_id": 1,
      "created_at": "2026-06-14 14:40:30.123456"
    }
  ]
  ```

#### 2. Get Issue by ID
- **Endpoint:** `GET /api/issues/?id=1`
- **Description:** Retrieve a specific issue by ID
- **Query Parameters:**
  - `id` (required): Issue ID
- **Response (Success - 200):**
  ```json
  {
    "id": 1,
    "title": "Login button not working",
    "description": "Users cannot click the login button",
    "status": "open",
    "priority": "critical",
    "reporter_id": 1,
    "created_at": "2026-06-14 14:40:30.123456"
  }
  ```
- **Response (Not Found - 404):**
  ```json
  {"error": "Issue not found"}
  ```

#### 3. Filter Issues by Status
- **Endpoint:** `GET /api/issues/?status=open`
- **Description:** Retrieve issues filtered by status
- **Query Parameters:**
  - `status` (optional): Filter by status (open, in_progress, resolved, closed)
- **Response:**
  ```json
  [
    {
      "id": 1,
      "title": "Login button not working",
      "description": "Users cannot click the login button",
      "status": "open",
      "priority": "critical",
      "reporter_id": 1,
      "created_at": "2026-06-14 14:40:30.123456"
    }
  ]
  ```

#### 4. Create Issue
- **Endpoint:** `POST /api/issues/`
- **Description:** Create a new issue
- **Request Body:**
  ```json
  {
    "id": 1,
    "title": "Login button not working",
    "description": "Users cannot click the login button",
    "status": "open",
    "priority": "critical",
    "reporter_id": 1
  }
  ```
- **Priority Levels:** `low`, `medium`, `high`, `critical`
- **Status Values:** `open`, `in_progress`, `resolved`, `closed`
- **Response (Success - 201):**
  ```json
  {
    "id": 1,
    "title": "Login button not working",
    "description": "Users cannot click the login button",
    "status": "open",
    "priority": "critical",
    "reporter_id": 1,
    "created_at": "2026-06-14 14:40:30.123456",
    "message": "[URGENT] Login button not working — needs immediate attention"
  }
  ```
- **Response (Validation Error - 400):**
  ```json
  {"error": "Invalid reporter"}
  ```

#### 5. Update Issue Status (PATCH)
- **Endpoint:** `PATCH /api/issues/?id=1`
- **Description:** Update an issue's status
- **Query Parameters:**
  - `id` (required): Issue ID
- **Request Body:**
  ```json
  {
    "status": "in_progress"
  }
  ```
- **Response (Success - 200):**
  ```json
  {
    "id": 1,
    "title": "Login button not working",
    "description": "Users cannot click the login button",
    "status": "in_progress",
    "priority": "critical",
    "reporter_id": 1,
    "created_at": "2026-06-14 14:40:30.123456"
  }
  ```
- **Response (Invalid Status - 400):**
  ```json
  {"error": "Invalid status"}
  ```
- **Response (Not Found - 404):**
  ```json
  {"error": "Issue not found"}
  ```

---

## Issue Priority Types

### Critical Issue
- Automatically marked with `[URGENT]` in description
- Message format: `[URGENT] {title} — needs immediate attention`

### Low Priority Issue
- Marked as low priority
- Message format: `{title} — low priority, handle when free`

### Standard Issue
- Default issue type
- Message format: `{title} [{priority}]`

---

## Example Usage with cURL

### Create a Reporter
```bash
curl -X POST http://localhost:8000/api/reporters/ \
  -H "Content-Type: application/json" \
  -d '{
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "team": "Backend"
  }'
```

### Create an Issue
```bash
curl -X POST http://localhost:8000/api/issues/ \
  -H "Content-Type: application/json" \
  -d '{
    "id": 1,
    "title": "Login button not working",
    "description": "Users cannot click the login button",
    "status": "open",
    "priority": "critical",
    "reporter_id": 1
  }'
```

### Update Issue Status
```bash
curl -X PATCH http://localhost:8000/api/issues/?id=1 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "resolved"
  }'
```

### Get All Issues
```bash
curl http://localhost:8000/api/issues/
```

### Filter Issues by Status
```bash
curl http://localhost:8000/api/issues/?status=open
```

---

## Validation Rules

### Reporter
- `name`: Cannot be empty
- `email`: Must contain '@' symbol

### Issue
- `title`: Cannot be empty
- `status`: Must be one of: `open`, `in_progress`, `resolved`, `closed`
- `priority`: Must be one of: `low`, `medium`, `high`, `critical`
- `reporter_id`: Must exist in reporters.json

---

## Data Storage

Data is persisted as JSON files in the `issues/` directory:
- `reporters.json` - Stores all reporter data
- `issues.json` - Stores all issue data

Each file is automatically created if it doesn't exist.