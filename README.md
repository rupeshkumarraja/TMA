# Trekking Management Application (TMA V2)

## 1. Project Overview

The Trekking Management Application (TMA V2) is a full-stack web application for managing trekking activities, trek staff, trekkers, bookings, trek availability, and administrative operations.

The application provides role-based functionality for:

- Admin
- Trek Staff
- User / Trekker

The project is designed to replace manual trekking management with a centralized web-based application.

### Main Technologies

- Flask REST API
- Vue.js frontend
- SQLite database
- Redis caching and message broker
- Celery background and scheduled jobs
- Bootstrap CSS

The application is intended to run locally for demonstration and evaluation.

---

# 2. Problem Statement

Trekking organizations need to manage trekking routes, staff, participants, bookings, available slots, and trekking history.

Manual management can make it difficult to:

- Track available trek slots
- Manage trek staff
- Manage trekking routes
- Track user registrations
- Prevent duplicate bookings
- Prevent overbooking
- Maintain booking history
- Generate activity reports
- Send reminders
- Manage trekking statistics

TMA provides a centralized system where Admins, Trek Staff, and Trekkers can perform their respective operations according to their roles.

---

# 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Flask | REST API framework |
| Flask-SQLAlchemy | Database ORM |
| Flask-CORS | Frontend/backend communication |
| Vue.js | Frontend framework |
| Vue Router | Frontend navigation |
| Bootstrap | UI styling |
| SQLite | Persistent database |
| Redis | Caching and Celery message broker |
| Celery | Background and scheduled jobs |
| HTML | Frontend structure |
| JavaScript | Frontend functionality |
| CSV | Booking history export |

---

# 4. Application Architecture

The application follows a frontend-backend architecture.

```text
                    Trekking Management Application
                              |
             +----------------+----------------+
             |                                 |
        Vue.js Frontend                   Flask Backend
             |                                 |
             |                         +-------+-------+
             |                         |               |
             |                      SQLite          Redis
             |                                         |
             |                                      Celery
             |                                         |
             |                              Background Jobs
             |
             +------------ REST API ------------------+
```

The Vue.js frontend communicates with the Flask backend through REST API endpoints.

The Flask backend handles:

- Authentication
- Role-based authorization
- Trek management
- Staff management
- Booking management
- Database operations
- Redis caching
- Background jobs
- CSV export processing

---

# 5. Project Structure

```text
trekking_app/
│
├── .gitignore
├── README.md
├── structure.txt
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── trekking.db
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── booking.py
│   │   ├── trek.py
│   │   └── user.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── auth.py
│   │   ├── staff.py
│   │   └── user.py
│   │
│   ├── tasks/
│   │   ├── __init__.py
│   │   └── jobs.py
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── cache.py
│   │   └── security.py
│   │
│   └── exports/
│
└── frontend/
    ├── package.json
    ├── package-lock.json
    │
    ├── public/
    │   └── index.html
    │
    └── src/
        ├── api.js
        ├── App.vue
        ├── auth.js
        ├── main.js
        ├── router.js
        ├── vue.config.js
        │
        └── components/
            ├── AdminDashboard.vue
            ├── Login.vue
            ├── StaffDashboard.vue
            ├── TrekList.vue
            └── UserDashboard.vue
```

---

# 6. Backend Structure

## `backend/app.py`

The main Flask application file.

It is responsible for:

- Creating the Flask application
- Configuring SQLite
- Initializing SQLAlchemy
- Enabling CORS
- Registering API blueprints
- Creating the required export directory
- Creating the initial Admin account if one does not exist
- Starting the Flask development server

The backend runs on:

```text
http://127.0.0.1:5000
```

---

# 7. Database Models

The main database models are located in:

```text
backend/models/
```

## User

`backend/models/user.py`

The User model supports the application's main roles:

```text
admin
staff
user
```

User information includes authentication and role-related information.

## Trek

`backend/models/trek.py`

The Trek model stores information such as:

- Trek ID
- Trek name
- Location
- Difficulty
- Duration
- Available slots
- Assigned staff
- Status
- Start date
- End date

## Booking

`backend/models/booking.py`

The Booking model stores information such as:

- Booking ID
- User ID
- Trek ID
- Booking date
- Booking status

---

# 8. Backend Routes

The backend routes are organized into separate Flask blueprints.

## `routes/auth.py`

Handles authentication functionality including:

- User registration
- Login
- Logout
- Current-user information
- Password handling

Admin registration is not provided.

## `routes/admin.py`

Handles Admin operations including:

- Trek management
- Staff management
- Staff assignment
- User management
- Booking management
- Search
- Statistics and administrative operations

## `routes/staff.py`

Handles Trek Staff operations including:

- Viewing assigned treks
- Updating trek information
- Managing available slots
- Updating trek status
- Viewing participants
- Completing treks

## `routes/user.py`

Handles Trekker operations including:

- Viewing available treks
- Searching and filtering
- Booking treks
- Viewing bookings
- Cancelling bookings
- Viewing booking history
- Updating profile information
- Triggering CSV booking-history export

---

# 9. Frontend Structure

The frontend is developed using Vue.js.

## Main Files

### `App.vue`

Main Vue application component.

### `main.js`

Entry point of the Vue application.

### `router.js`

Handles Vue Router navigation.

### `api.js`

Provides the frontend API helper used to communicate with the Flask backend.

### `auth.js`

Handles frontend authentication state.

### `vue.config.js`

Contains Vue CLI development configuration, including the API proxy used during local development.

---

# 10. Frontend Components

## `Login.vue`

Provides the login interface for Admins, Staff, and Trekkers.

## `TrekList.vue`

Displays available trekking routes and their information.

## `UserDashboard.vue`

Provides the Trekker dashboard.

The dashboard supports functionality such as:

- Viewing available treks
- Viewing bookings
- Viewing booking status
- Cancelling bookings
- Viewing trekking history
- Exporting booking history as CSV

## `StaffDashboard.vue`

Provides the Trek Staff dashboard.

The dashboard supports:

- Viewing assigned treks
- Viewing available slots
- Viewing participants
- Updating trek information
- Updating trek status
- Completing treks

## `AdminDashboard.vue`

Provides the Admin dashboard.

The dashboard supports administrative operations such as:

- Trek management
- Staff management
- Staff assignment
- User management
- Booking management
- Statistics

---

# 11. User Roles

## Admin

The Admin is the highest-level role.

The Admin can:

- Create and manage treks
- Update trek information
- Remove treks
- Create Trek Staff accounts
- Assign staff to treks
- View users
- View staff
- View bookings
- Manage users and staff
- View application statistics
- Perform administrative operations

The Admin account is created automatically when the Flask application is initialized if an Admin account does not already exist.

There is no Admin registration page.

---

## Trek Staff

Trek Staff accounts are created by the Admin.

Staff can:

- Log in
- View assigned treks
- Update assigned trek information
- Manage available slots
- View registered participants
- Update trek status
- Mark assigned treks as completed

Staff access is restricted to the treks assigned to them.

---

## User / Trekker

Trekkers can register themselves.

Users can:

- Register
- Log in
- Update their profile
- View available treks
- Search and filter treks
- Book treks
- View booking status
- Cancel bookings
- View booking history
- Export booking history as CSV

---

# 12. Trek Management

A trek contains information such as:

```text
Trek ID
Trek Name
Location
Difficulty
Duration
Available Slots
Assigned Staff
Status
Start Date
End Date
```

Difficulty levels include:

```text
Easy
Moderate
Hard
```

Trek status values used by the application can include:

```text
Pending
Approved
Open
Closed
Completed
```

---

# 13. Booking Management

A booking represents a user's registration for a trek.

A booking contains:

```text
Booking ID
User ID
Trek ID
Booking Date
Status
```

Booking statuses include:

```text
Booked
Cancelled
Completed
```

The booking system checks:

1. Whether the trek exists.
2. Whether the trek is open for booking.
3. Whether the user has already booked the trek.
4. Whether available slots remain.
5. Whether the booking can be created.

These checks help prevent duplicate bookings and overbooking.

---

# 14. Staff Management

The Admin can create and manage Trek Staff.

Staff operations include:

- Creating staff accounts
- Updating staff information
- Assigning staff to treks
- Viewing staff
- Deactivating staff where supported

Staff members can only manage treks assigned to them.

---

# 15. Authentication and Authorization

The application uses role-based authentication and authorization.

The supported roles are:

```text
Admin
Staff
User
```

Role-based access control ensures that users cannot access functionality outside their assigned permissions.

Examples:

- A Trekker cannot access Admin functionality.
- A Staff member cannot manage every trek.
- A Staff member can manage only assigned treks.
- Admin has access to administrative functionality.

Passwords are stored using password hashing rather than plain-text storage.

---

# 16. Running the Backend

## Step 1: Create and activate the virtual environment

From the project directory on Windows:

```bat
python -m venv venv
venv\Scripts\activate
```

After activation, the terminal should show:

```text
(venv)
```

## Step 2: Install backend dependencies

```bat
cd backend
pip install -r requirements.txt
```

## Step 3: Start Flask

```bat
python app.py
```

The backend runs at:

```text
http://127.0.0.1:5000
```

---

# 17. Running the Frontend

Open another terminal.

Activate the same virtual environment if required for the local project workflow, then navigate to the frontend:

```bat
cd frontend
```

Install JavaScript dependencies:

```bat
npm install
```

Start the Vue development server:

```bat
npm run serve
```

The frontend runs through the Vue development server, normally at:

```text
http://localhost:8080
```

The Vue development proxy forwards `/api` requests to the Flask backend.

---

# 18. Redis

Redis is used for:

- Application caching
- Celery message brokering
- Celery task results

For the Windows local development setup, Redis can be run using Docker.

Example:

```bat
docker run -d --name tma-redis -p 6379:6379 redis:latest
```

Check that the Redis container is running:

```bat
docker exec -it tma-redis redis-cli ping
```

Expected output:

```text
PONG
```

Redis should be running when testing Redis-dependent functionality.

---

# 19. Redis Caching

Redis caching is implemented in:

```text
backend/utils/cache.py
```

Caching is used to reduce repeated database queries for frequently requested information.

Cached values use an expiration time.

Cache invalidation is performed when relevant application data changes so that stale information does not remain available indefinitely.

---

# 20. Celery Background Jobs

Celery is used for asynchronous and scheduled background tasks.

The task implementation is located at:

```text
backend/tasks/jobs.py
```

Redis is used as the Celery broker and result backend.

## Start the Celery Worker

From the `backend` directory:

```bat
celery -A tasks.jobs.celery worker --loglevel=info --pool=solo
```

The `--pool=solo` option is used for Windows compatibility.

Keep the worker terminal running while testing background tasks.

## Start Celery Beat

In another terminal:

```bat
cd backend
celery -A tasks.jobs.celery beat --loglevel=info
```

Celery Beat schedules recurring tasks.

---

# 21. Daily Reminder Job

The application includes a scheduled daily reminder task.

The task can identify upcoming trekking activities and send configured notifications.

The Celery schedule is configured in:

```text
backend/tasks/jobs.py
```

The application uses the configured notification method when notification settings are available.

---

# 22. Monthly Activity Report

The application includes a scheduled monthly activity report task.

The report can summarize application activity such as:

- Trek activity
- User participation
- Booking information
- Trek statistics

The scheduled task is configured to run monthly using Celery Beat.

---

# 23. Email and Notification Configuration

Notification configuration is controlled through environment variables where applicable.

Example variables include:

```text
SMTP_HOST
SMTP_PORT
SMTP_USERNAME
SMTP_PASSWORD
SMTP_FROM
GCHAT_WEBHOOK_URL
```

Sensitive credentials must not be committed to Git.

If notification configuration is not provided, the corresponding external notification functionality may not operate.

---

# 24. Booking History CSV Export

Users can request a CSV export of their booking history from the User Dashboard.

The export is processed asynchronously using Celery.

The export contains information such as:

```text
User ID
Trek Name
Location
Booking Status
Booking Date
Trek Start Date
Trek End Date
```

### Export flow

```text
User clicks Export
        |
        v
Flask creates Celery task
        |
        v
Redis queues task
        |
        v
Celery Worker processes task
        |
        v
CSV file is created
        |
        v
User downloads CSV
```

The generated files are stored in:

```text
backend/exports/
```

---

# 25. Search and Filtering

Trekkers can search and filter available treks.

Filtering can include information such as:

- Difficulty
- Location
- Duration

The purpose is to help users find suitable trekking routes efficiently.

Administrative functionality also provides search and management operations where supported by the application.

---

# 26. Database

The application uses SQLite.

Database file:

```text
backend/trekking.db
```

The Flask application initializes the database using Flask-SQLAlchemy.

The database contains application information such as:

- Users
- Treks
- Bookings
- Staff information
- Related application data

The database should be managed through the application rather than manually recreating tables.

---

# 27. Database Relationships

The main relationship structure is:

```text
User
 |
 +---- Booking ---- Trek
                       |
                       +---- Assigned Staff
```

A user can have multiple bookings.

A trek can have multiple bookings.

Staff members can be assigned to treks according to the application's staff-assignment rules.

---

# 28. Application Flow

## Admin Flow

```text
Admin Login
     |
     v
Admin Dashboard
     |
     +---- Manage Treks
     |
     +---- Manage Staff
     |
     +---- Assign Staff
     |
     +---- Manage Users
     |
     +---- Manage Bookings
     |
     +---- View Statistics
```

## Staff Flow

```text
Staff Login
     |
     v
Staff Dashboard
     |
     +---- View Assigned Treks
     |
     +---- Manage Slots
     |
     +---- Update Trek Status
     |
     +---- View Participants
     |
     +---- Complete Trek
```

## User Flow

```text
User Registration
       |
       v
User Login
       |
       v
User Dashboard
       |
       +---- Search Treks
       |
       +---- Filter Treks
       |
       +---- View Trek Details
       |
       +---- Book Trek
       |
       +---- View Booking
       |
       +---- Cancel Booking
       |
       +---- View History
       |
       +---- Export History
```

---

# 29. API Organization

The Flask backend is organized into route modules.

```text
/api/...
```

The main route modules are:

```text
backend/routes/auth.py
backend/routes/admin.py
backend/routes/staff.py
backend/routes/user.py
```

The Vue frontend communicates with the backend through:

```text
frontend/src/api.js
```

During local development, the Vue development server proxies API requests to Flask.

---

# 30. Frontend Routing

Vue Router is used for frontend navigation.

The configuration is located at:

```text
frontend/src/router.js
```

The application displays the appropriate dashboard based on the authenticated user's role.

---

# 31. Security and Validation

The application includes backend validation and role-based authorization.

Security-related considerations include:

- Password hashing
- Authentication checks
- Role-based authorization
- Booking validation
- Duplicate booking prevention
- Overbooking prevention
- Staff access restrictions
- Environment variables for sensitive configuration
- Protected CSV download paths

Sensitive values such as passwords, SMTP credentials, and webhook URLs should never be committed to the repository.

---

# 32. Environment Variables

Sensitive or configurable values can be supplied through environment variables.

Examples:

```text
ADMIN_USERNAME
ADMIN_EMAIL
ADMIN_PASSWORD

SECRET_KEY

REDIS_URL

SMTP_HOST
SMTP_PORT
SMTP_USERNAME
SMTP_PASSWORD
SMTP_FROM

GCHAT_WEBHOOK_URL
```

Do not commit actual passwords, API keys, SMTP credentials, or webhook URLs.

---

# 33. Git and Ignored Files

The repository should exclude generated or sensitive files such as:

```text
venv/
backend/venv/
frontend/node_modules/
__pycache__/
*.pyc
.env
```

Sensitive configuration must not be committed.

Generated export files should also be excluded if they are not required for submission.

---

# 34. Testing Checklist

Before submission, test the following.

## Authentication

- User registration
- User login
- Staff login
- Admin login
- Invalid login credentials
- Unauthorized access

## Trek Management

- Create trek
- Update trek
- Change trek status
- Assign staff
- Update available slots

## Booking

- Book an open trek
- Prevent duplicate booking
- Prevent overbooking
- Cancel booking
- View booking history

## Staff

- View assigned treks
- Prevent access to unassigned treks
- Update assigned trek information
- Mark trek as completed

## Redis

- Start Redis
- Verify Redis responds with `PONG`
- Verify cache-dependent functionality

## Celery

- Start Celery Worker
- Start Celery Beat
- Test asynchronous tasks
- Test scheduled tasks
- Test CSV export

---

# 35. Manual Celery Task Testing

The daily reminder task can be tested manually from the `backend` directory:

```bat
python -c "from tasks.jobs import send_daily_reminders as t; print(t())"
```

The CSV export task can also be tested through the application's User Dashboard.

---

# 36. Complete Local Setup

For a complete local demonstration, the following services can be run.

### Terminal 1 — Redis

Start the Redis Docker container:

```bat
docker run -d --name tma-redis -p 6379:6379 redis:latest
```

If the container already exists, start it with:

```bat
docker start tma-redis
```

Check Redis:

```bat
docker exec -it tma-redis redis-cli ping
```

Expected:

```text
PONG
```

### Terminal 2 — Flask Backend

```bat
cd backend
venv\Scripts\activate
python app.py
```

### Terminal 3 — Vue Frontend

```bat
cd frontend
npm run serve
```

### Terminal 4 — Celery Worker

```bat
cd backend
venv\Scripts\activate
celery -A tasks.jobs.celery worker --loglevel=info --pool=solo
```

### Terminal 5 — Celery Beat

```bat
cd backend
venv\Scripts\activate
celery -A tasks.jobs.celery beat --loglevel=info
```

Celery Worker and Celery Beat terminals should remain open while demonstrating background jobs.

---

# 37. Admin Configuration

The initial Admin account is created automatically when the Flask application starts if no Admin account already exists.

The credentials can be configured using:

```text
ADMIN_USERNAME
ADMIN_EMAIL
ADMIN_PASSWORD
```

If these variables are not configured, the application's development defaults are used.

For a real deployment, the default development password should be changed through environment configuration.

Credentials should never be committed to Git.

---

# 38. Reports and Statistics

The Admin functionality provides application-level statistics and management information where supported.

Examples include:

- Total treks
- Total users
- Total staff
- Total bookings
- Trek participation
- Booking information
- Trek history
- Monthly activity information

The monthly activity report is processed by the Celery background-job system.

---

# 39. Responsive Design

Bootstrap is used for responsive UI styling.

The application is designed to provide usable interfaces for:

- Admin
- Trek Staff
- Trekkers

The Vue frontend can be accessed from a desktop browser during local demonstration.

---

# 40. Final Testing Before Submission

Before creating the final submission, perform a complete end-to-end test.

1. Create and activate the Python virtual environment.
2. Install backend dependencies.
3. Install frontend dependencies.
4. Start Redis.
5. Verify Redis with `PONG`.
6. Start Flask.
7. Start Vue.
8. Start Celery Worker.
9. Start Celery Beat.
10. Verify Admin login.
11. Verify Trekker registration.
12. Verify Staff creation by Admin.
13. Verify staff assignment.
14. Verify trek creation and management.
15. Verify trek search and filtering.
16. Verify booking.
17. Verify duplicate-booking prevention.
18. Verify overbooking prevention.
19. Verify booking cancellation.
20. Verify trekking history.
21. Verify CSV export.
22. Verify Redis caching.
23. Verify Celery tasks.
24. Verify scheduled jobs.
25. Check `.gitignore`.
26. Remove unnecessary generated files.
27. Remove sensitive credentials.
28. Test the complete application again from start to finish.

---

# 41. AI/LLM Declaration

AI/LLM tools were used during the development of this project as a development aid.

The AI was used to assist with:

- Understanding programming concepts
- Writing and improving parts of the code
- Debugging and identifying possible issues
- Improving documentation and README content
- Understanding errors and possible solutions
- Structuring parts of the application

The final code was reviewed, integrated, tested, and modified by me.

I am responsible for the submitted project and understand the application's architecture, database structure, APIs, authentication, role-based functionality, booking system, caching, and background jobs.

I am also prepared to explain the implementation and make changes to the application during the viva.

---

# 42. Viva Preparation

The following topics should be understood before the viva:

- Flask application structure
- Vue.js application structure
- REST API communication
- SQLite database
- Flask-SQLAlchemy
- Database models and relationships
- Authentication
- Password hashing
- Role-based authorization
- Admin functionality
- Staff functionality
- User functionality
- Booking validation
- Duplicate booking prevention
- Overbooking prevention
- Redis caching
- Celery workers
- Celery Beat
- Scheduled tasks
- Asynchronous CSV export
- Environment variables
- Frontend-backend communication
- Vue development proxy

The application should be capable of being run locally during the demonstration.

---

# 43. Project Submission

The final submission should contain the required source code and documentation.

Before creating the final ZIP file, remove unnecessary generated files such as:

```text
venv/
backend/venv/
frontend/node_modules/
__pycache__/
*.pyc
```

Do not include:

```text
.env
Passwords
API keys
SMTP credentials
Google Chat webhook URLs
Other private credentials
```

Keep the required source code, configuration, README, and project documentation.

---

# 44. Conclusion

The Trekking Management Application provides a centralized platform for managing trekking activities.

The application allows:

- Admins to manage the trekking system
- Admins to create and assign Trek Staff
- Staff to manage their assigned treks
- Trekkers to register and book treks
- The system to prevent duplicate bookings and overbooking
- Redis to provide caching and support Celery
- Celery to process asynchronous and scheduled tasks
- Users to view and export their booking history

The application is designed as a modular full-stack system that can be demonstrated locally using Flask, Vue.js, SQLite, Redis, and Celery.