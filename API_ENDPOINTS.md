# Hostel Management API Endpoints

## Authentication
- `POST /auth/login` - User login
- `POST /auth/register` - User registration

## Super Admin Endpoints (`/super-admin`)
### Hostel Management
- `POST /super-admin/hostels` - Create new hostel
- `GET /super-admin/hostels` - Get all hostels with statistics
- `PUT /super-admin/hostels/{hostel_id}` - Update hostel
- `DELETE /super-admin/hostels/{hostel_id}` - Delete hostel

### User Management
- `POST /super-admin/users` - Create new user
- `GET /super-admin/users` - Get all users (with role filter)
- `PUT /super-admin/users/{user_id}/role` - Update user role
- `DELETE /super-admin/users/{user_id}` - Delete user

### Assignments
- `POST /super-admin/assign-admin-hostel` - Assign admin to hostel
- `DELETE /super-admin/admin-hostel/{assignment_id}` - Remove admin assignment
- `POST /super-admin/assign-supervisor` - Assign supervisor to hostel

### Analytics
- `GET /super-admin/analytics/overview` - System overview analytics

## Admin Endpoints (`/admin`)
### Hostel Management
- `POST /admin/assign-hostel` - Assign hostel to admin
- `GET /admin/hostels` - Get managed hostels

### User Management
- `POST /admin/users` - Create new user
- `GET /admin/users` - Get users list
- `PUT /admin/users/{user_id}/status` - Update user status

### Review Management
- `GET /admin/reviews` - Get reviews (with filters)
- `PUT /admin/reviews/{review_id}/approve` - Approve/reject review
- `DELETE /admin/reviews/{review_id}` - Delete review

### Maintenance Management
- `GET /admin/maintenance/requests` - Get maintenance requests
- `PUT /admin/maintenance/requests/{request_id}/approve` - Approve maintenance request
- `GET /admin/maintenance/complaints` - Get complaints
- `PUT /admin/maintenance/complaints/{complaint_id}/status` - Update complaint status

### Leave Management
- `GET /admin/leave/requests` - Get leave requests
- `PUT /admin/leave/requests/{request_id}/status` - Update leave request status

### Notice Management
- `POST /admin/notices` - Create notice
- `GET /admin/notices` - Get notices
- `PUT /admin/notices/{notice_id}` - Update notice
- `DELETE /admin/notices/{notice_id}` - Delete notice

### Payment Management
- `GET /admin/payments` - Get payments
- `PUT /admin/payments/{payment_id}/status` - Update payment status

### Maintenance Cost Tracking
- `POST /admin/maintenance/costs` - Add maintenance cost
- `GET /admin/maintenance/costs` - Get maintenance costs
- `PUT /admin/maintenance/costs/{cost_id}/paid` - Mark cost as paid

### Preventive Maintenance
- `POST /admin/preventive-maintenance/schedules` - Create preventive schedule
- `GET /admin/preventive-maintenance/schedules` - Get preventive schedules
- `GET /admin/preventive-maintenance/due` - Get due maintenance
- `POST /admin/preventive-maintenance/tasks` - Create preventive task
- `PUT /admin/preventive-maintenance/tasks/{task_id}` - Update preventive task

### Analytics
- `GET /admin/analytics/maintenance-costs` - Maintenance cost analytics
- `GET /admin/analytics/review-summary` - Review analytics

## Supervisor Endpoints (`/supervisor`)
### Attendance Management
- `POST /supervisor/attendance/mark` - Mark individual attendance
- `POST /supervisor/attendance/bulk-mark` - Bulk mark attendance
- `GET /supervisor/attendance/report` - Get attendance report
- `GET /supervisor/students` - Get hostel students

### Maintenance Management
- `POST /supervisor/maintenance/request` - Create maintenance request
- `GET /supervisor/maintenance/requests` - Get maintenance requests
- `PUT /supervisor/maintenance/requests/{request_id}/status` - Update maintenance status

### Complaint Management
- `GET /supervisor/complaints` - Get complaints
- `PUT /supervisor/complaints/{complaint_id}/assign` - Assign complaint

### Leave Management
- `GET /supervisor/leave/requests` - Get leave requests
- `PUT /supervisor/leave/requests/{request_id}/review` - Review leave request

## Student Endpoints (`/student`)
### Review System
- `POST /student/reviews/{hostel_id}` - Post review
- `GET /student/reviews/my` - Get my reviews
- `PUT /student/reviews/{review_id}` - Update review
- `POST /student/reviews/{review_id}/helpful` - Mark review helpful

### Leave Application
- `POST /student/leave/apply` - Apply for leave
- `GET /student/leave/my` - Get my leave requests
- `PUT /student/leave/{request_id}/cancel` - Cancel leave request

### Complaint System
- `POST /student/complaints` - Submit complaint
- `GET /student/complaints/my` - Get my complaints

### Information Access
- `GET /student/notices` - Get notices
- `GET /student/attendance/my` - Get my attendance

## Visitor Endpoints (`/visitor`)
### Hostel Information
- `GET /visitor/hostels` - List all hostels with ratings
- `GET /visitor/hostels/{hostel_id}` - Get hostel details
- `GET /visitor/hostels/{hostel_id}/reviews` - Get hostel reviews
- `GET /visitor/hostels/{hostel_id}/notices` - Get public notices
- `GET /visitor/search/hostels` - Search hostels

### Review System
- `POST /visitor/reviews/{hostel_id}` - Submit anonymous review

## Webhook Endpoints (`/webhooks`)
- Payment webhook endpoints (implementation depends on payment gateway)

## Key Features Implemented

### 1. Review & Rating System
- ✅ Review submission APIs
- ✅ Review moderation/approval
- ✅ Spam detection and inappropriate content filtering
- ✅ Helpful voting system
- ✅ Review display with sorting options
- ✅ Rating aggregation and statistics

### 2. Maintenance Management
- ✅ Maintenance request logging
- ✅ Categorization and priority assignment
- ✅ Status tracking and staff assignment
- ✅ Cost tracking and budget allocation
- ✅ Preventive maintenance scheduling
- ✅ Recurring task setup and calendar management
- ✅ Supervisor request submission and admin approval workflow

### 3. Leave Application Management
- ✅ Student leave requests with supervisor approval
- ✅ Leave balance tracking
- ✅ Workflow management

### 4. Advanced Features
- ✅ Preventive Maintenance Scheduler
- ✅ Review & Rating System with moderation
- ✅ Payment tracking and management
- ✅ Analytics and reporting endpoints
- ✅ Cost tracking by category and vendor
- ✅ Maintenance budget allocation per hostel

### 5. User Management & RBAC
- ✅ Role-based access control
- ✅ User creation and management
- ✅ Admin-hostel assignments
- ✅ Supervisor assignments

### 6. Analytics & Reporting
- ✅ System overview analytics
- ✅ Maintenance cost analytics
- ✅ Review summary analytics
- ✅ Payment tracking

## Authentication & Authorization
All endpoints (except visitor endpoints and auth) require JWT authentication. Role-based access control is implemented:

- **SUPER_ADMIN**: Full system access
- **ADMIN**: Hostel-specific management
- **SUPERVISOR**: Hostel operations (attendance, maintenance, complaints)
- **STUDENT**: Personal data and applications
- **VISITOR**: Public information access

## Response Format
All endpoints return JSON responses with consistent error handling and status codes.

## Database Models
The system includes comprehensive models for:
- Users and roles
- Hostels and assignments
- Reviews and ratings
- Maintenance requests and costs
- Leave applications
- Notices and announcements
- Attendance tracking
- Payment management
- Preventive maintenance scheduling