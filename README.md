# Hostel Management API (FastAPI + PostgreSQL)

## Quick start

```bash
python -m venv .venv
# Windows: .\.venv\Scripts\Activate.ps1
# Linux/Mac:
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
alembic upgrade head  # after 'alembic revision --autogenerate -m "init"' the first time
uvicorn app.main:app --reload --port 8000
```

### Docker
```bash
docker compose up --build
```

### Migrations
- Configure `alembic/alembic.ini` and run:
```bash
alembic revision --autogenerate -m "init schema"
alembic upgrade head
```

## 🔐 How to Login

### 1. Seed Default Users (Recommended)
Run the seeding script to create default users:
```bash
python scripts/seed_data.py
```

This creates the following default users:

| Role | Email | Password | Description |
|------|-------|----------|-------------|
| **SUPER_ADMIN** | admin@hostel.com | admin123 | Full system access |
| **ADMIN** | admin1@hostel.com | admin123 | Hostel management |
| **SUPERVISOR** | supervisor1@hostel.com | super123 | Maintenance & attendance |
| **STUDENT** | student1@hostel.com | student123 | Reviews & complaints |
| **STUDENT** | student2@hostel.com | student123 | Reviews & complaints |

### 2. Login via API

**Endpoint:** `POST /auth/login`

**Request Body:**
```json
{
  "email": "admin@hostel.com",
  "password": "admin123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 3. Using the Token

Include the token in the Authorization header for protected endpoints:
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### 4. API Testing Examples

#### Login with cURL:
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@hostel.com", "password": "admin123"}'
```

#### Access Protected Endpoint:
```bash
curl -X GET "http://localhost:8000/admin/hostels" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### 5. Interactive API Documentation

Visit `http://localhost:8000/docs` for Swagger UI where you can:
1. Click on `/auth/login` endpoint
2. Click "Try it out"
3. Enter credentials
4. Copy the returned token
5. Click "Authorize" button at the top
6. Enter: `Bearer YOUR_TOKEN_HERE`
7. Now you can test all protected endpoints

### 6. Create Custom Users

#### Via API (requires SUPER_ADMIN token):
```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_SUPER_ADMIN_TOKEN" \
  -d '{
    "email": "newuser@example.com",
    "full_name": "New User",
    "password": "password123",
    "role": "STUDENT"
  }'
```

#### Via Script:
```bash
python scripts/create_super_admin.py
```

## 🎯 Role-Based Access

### SUPER_ADMIN
- Full system access
- Create/manage hostels
- Create/manage all users
- System analytics

### ADMIN  
- Manage assigned hostels
- Review moderation
- Maintenance approvals
- User management

### SUPERVISOR
- Attendance marking
- Maintenance requests
- Task assignments
- Cost tracking

### STUDENT
- Submit reviews
- Apply for leave
- File complaints
- View notices

### VISITOR (Public)
- View hostels
- Read reviews
- Submit anonymous reviews

## 📚 API Endpoints Overview

### Authentication
- `POST /auth/login` - User login
- `POST /auth/register` - User registration

### Reviews & Ratings (50+ endpoints)
- `GET /visitor/hostels` - List hostels with ratings
- `POST /student/reviews/{hostel_id}` - Submit review
- `GET /admin/reviews/pending` - Moderate reviews

### Maintenance Management (30+ endpoints)  
- `POST /supervisor/maintenance/requests` - Create maintenance request
- `GET /admin/maintenance/requests/high-value` - Approve high-value repairs
- `GET /supervisor/maintenance/analytics` - View analytics

### Advanced Features (20+ endpoints)
- `POST /supervisor/maintenance/tasks` - Assign tasks
- `GET /admin/preventive-maintenance/due` - Preventive maintenance
- `POST /student/leave/apply` - Leave applications

## 🚀 Quick Test Workflow

1. **Start the server:** `uvicorn app.main:app --reload`
2. **Seed data:** `python scripts/seed_data.py`  
3. **Visit:** `http://localhost:8000/docs`
4. **Login as Super Admin:** admin@hostel.com / admin123
5. **Test any endpoint with the token**

### Default Modules
- Auth (JWT)
- Super Admin (hostel create)
- Admin (assign hostels)
- Supervisor (attendance mark)
- Student (reviews)
- Visitor (public list)

Extend services/repositories as needed.
