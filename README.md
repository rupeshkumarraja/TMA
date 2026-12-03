# Trekking Management Application (V2)

## 1. Project Overview

The Trekking Management Application (TMA) is a full-stack web application designed to manage trekking activities, trek staff, trekkers, bookings, trek availability, and administrative operations.

The application provides separate functionality for three roles:

- Admin
- Trek Staff
- User (Trekker)

The system replaces manual management through spreadsheets, calls, and other offline methods with a centralized web-based application.

The application consists of:

- A Flask backend providing REST APIs
- A Vue.js frontend providing the user interface
- SQLite for persistent data storage
- Redis for caching and Celery task processing
- Celery for scheduled and asynchronous background jobs
- Bootstrap for responsive UI styling

---

# 2. Problem Statement

Adventure and trekking organizations need to manage multiple trekking routes, staff members, participants, bookings, and available slots.

Manual management can make it difficult to:

- Track available trek slots
- Manage trek staff
- Approve and update treks
- Track user registrations
- Prevent overbooking
- Maintain booking history
- Generate reports
- Send reminders to participants
- Manage trekking statistics

This application provides a centralized system where Admin, Trek Staff, and Trekkers can perform their respective activities according to their roles.

---

# 3. Technology Stack

The application uses the following technologies.

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Flask | Backend API framework |
| Vue.js | Frontend framework |
| Bootstrap | UI styling and responsive design |
| SQLite | Application database |
| Redis | Caching and Celery message broker |
| Celery | Background and scheduled jobs |
| HTML | Page structure |
| JavaScript | Frontend functionality |
| Jinja2 | Used only where required by Flask |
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
             |                         |               |
             |                         |            Celery
             |                         |               |
             |                         |        Background Jobs
             |                         |
             +-------- REST API -------+
```

The frontend communicates with the Flask backend through API endpoints.

The backend handles:

- Authentication
- Authorization
- Business logic
- Trek management
- Booking management
- Staff management
- Database operations
- Caching
- Background jobs

---

# 5. Project Structure

```text
.
├── .gitignore
├── README.md
├── structure.txt
│
├── backend
│   ├── app.py
│   ├── requirements.txt
│   ├── package-lock.json
│   ├── trekking.db
│   │
│   ├── models
│   │   ├── __init__.py
│   │   ├── booking.py
│   │   ├── trek.py
│   │   └── user.py
│   │
│   ├── routes
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── auth.py
│   │   ├── staff.py
│   │   └── user.py
│   │
│   ├── tasks
│   │   ├── __init__.py
│   │   └── jobs.py
│   │
│   ├── utils
│   │   ├── __init__.py
│   │   ├── cache.py
│   │   └── security.py
│   │
│   └── exports
│
└── frontend
    ├── package.json
    ├── package-lock.json
    │
    ├── public
    │   └── index.html
    │
    └── src
        ├── api.js
        ├── App.vue
        ├── auth.js
        ├── main.js
        ├── router.js
        ├── vue.config.js
        │
        └── components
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

- Creating and configuring the Flask application
- Initializing the database
- Registering routes
- Initializing application services
- Creating the initial Admin account
- Starting the backend server

The backend runs on port `5000`.

## `backend/models/`

Contains the application's database models.

### `user.py`

Handles user and role-related information.

Users can represent:

- Admin
- Trek Staff
- Trekker

### `trek.py`

Handles trek-related information such as:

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

### `booking.py`

Handles booking information such as:

- Booking ID
- User ID
- Trek ID
- Booking date
- Booking status
- Trekking history information

---

# 7. Backend Routes

The backend routes are divided according to application functionality.

## `routes/auth.py`

Handles authentication-related operations such as:

- User registration
- Login
- Authentication
- Logout
- Role information

## `routes/admin.py`

Handles Admin operations such as:

- Trek management
- Staff management
- Staff assignment
- User management
- Booking management
- Search
- Reports
- Statistics

## `routes/staff.py`

Handles Trek Staff operations such as:

- Viewing assigned treks
- Updating trek availability
- Updating trek status
- Viewing participants
- Updating trek completion status

## `routes/user.py`

Handles Trekker operations such as:

- Viewing available treks
- Searching treks
- Filtering treks
- Booking treks
- Viewing bookings
- Viewing trekking history
- Updating profile
- Exporting booking history

---

# 8. Frontend Structure

The frontend is developed using Vue.js.

## Main Files

### `App.vue`

The main Vue application component.

### `main.js`

The entry point of the Vue application.

### `router.js`

Handles frontend navigation and routes.

### `api.js`

Contains API communication between the Vue frontend and Flask backend.

### `auth.js`

Handles frontend authentication-related state and functionality.

### `vue.config.js`

Contains Vue CLI configuration, including development API proxy configuration.

---

# 9. Frontend Components

## `Login.vue`

Provides the login interface for Admin, Staff, and Trekkers.

## `TrekList.vue`

Displays available trekking routes and trek information.

Users can view relevant trek details before making a booking.

## `UserDashboard.vue`

Provides the Trekker dashboard.

It can display:

- Available treks
- Booked treks
- Booking status
- Trek history
- Profile information

## `StaffDashboard.vue`

Provides the Staff dashboard.

It can display:

- Assigned treks
- Available slots
- Registered participants
- Trek status
- Trek completion information

## `AdminDashboard.vue`

Provides the Admin dashboard.

It can display:

- Total treks
- Total users
- Total staff
- Total bookings
- Trek management
- Staff management
- User management
- Reports and statistics

---

# 10. User Roles

The application contains three primary roles.

## Admin

The Admin is the highest-level user.

Admin functionality includes:

- Manage trekking routes
- Create and update treks
- Remove treks
- Add Trek Staff
- Assign staff to treks
- View users
- View staff
- View bookings
- Search users, staff, and treks
- Deactivate users or staff
- Manage trek status
- View trekking statistics
- View historical trekking information
- View reports

Only one Admin account is intended to exist.

The Admin account is created programmatically when the application is initialized.

## Trek Staff

Trek Staff are created by the Admin.

Staff functionality includes:

- Login after being created by Admin
- View assigned treks
- Update available slots
- Update trek status
- View registered participants
- Manage participant information
- Mark treks as started or completed

Staff members can only manage treks assigned to them.

## User / Trekker

Trekkers can register themselves.

User functionality includes:

- Register
- Login
- Update profile
- View available treks
- Search treks
- Filter treks
- Book treks
- View booking status
- View trekking history
- Export booking history

---

# 11. Trek Management

A trek contains information such as:

```text
Trek ID
Trek Name
Location
Difficulty
Duration
Available Slots
Assigned Staff ID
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

Trek statuses can include:

```text
Pending
Approved
Open
Closed
Completed
```

The application can maintain additional trek information where required.

---

# 12. Booking Management

A booking represents a user's registration for a trek.

A booking contains information such as:

```text
Booking ID
User ID
Trek ID
Booking Date
Status
```

Possible booking statuses include:

```text
Booked
Cancelled
Completed
```

The system is designed to:

- Prevent duplicate bookings
- Prevent booking beyond available slots
- Allow booking only for open treks
- Maintain booking status
- Maintain trekking history

---

# 13. Staff Management

The Admin can create and manage Trek Staff.

Staff information can include:

```text
Staff ID
Name
Contact Details
Assigned Treks
Status
```

The Admin can:

- Add staff
- Update staff
- Assign staff to treks
- Deactivate staff
- View staff information

A staff member can manage only the treks assigned to them.

---

# 14. Authentication and Authorization

The application provides role-based authentication.

Users log in according to their assigned role.

The system differentiates between:

```text
Admin
Staff
User
```

Role-based authorization ensures that users cannot access functionality outside their assigned permissions.

For example:

- A Trekker cannot access Admin functionality.
- A Staff member cannot manage all treks.
- A Staff member can manage only assigned treks.
- Admin has access to administrative functionality.

The Admin is created programmatically and there is no Admin registration page.

Trekkers can register through the application.

---

# 15. Running the Backend

Make sure Python is installed.

Navigate to the backend directory:

```bash
cd backend
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Start the Flask application:

```bash
python app.py
```

The backend will run on:

```text
http://localhost:5000
```

---

# 16. Running the Frontend

Open a separate terminal.

Navigate to the frontend:

```bash
cd frontend
```

Install the required packages:

```bash
npm install
```

Start the Vue development server:

```bash
npm run serve
```

The frontend will be available through the Vue development server.

API requests are configured to communicate with the Flask backend on port `5000`.

---

# 17. Redis

Redis is used for application caching and as the message broker for Celery.

Redis should be running when testing:

- Caching
- Celery worker
- Celery scheduler
- Background jobs

The application can continue to operate without Redis for basic functionality, but Redis-dependent features will not work correctly.

---

# 18. Redis Caching

The application uses Redis caching for frequently accessed trek information.

Caching helps reduce repeated database queries and improve API response performance.

The cache implementation is located in:

```text
backend/utils/cache.py
```

Cached data uses an expiry time so that outdated information is not stored indefinitely.

Important data such as available slots and booking information is handled carefully so that caching does not result in incorrect booking availability.

---

# 19. Celery Background Jobs

Celery is used for background and scheduled tasks.

The task implementation is located in:

```text
backend/tasks/jobs.py
```

Redis acts as the Celery message broker.

## Start Celery Worker

From the backend directory:

```bash
cd backend
celery -A tasks.jobs.celery worker --loglevel=info --pool=solo
```

The `--pool=solo` option is useful when running Celery on Windows.

## Start Celery Scheduler

```bash
cd backend
celery -A tasks.jobs.celery beat --loglevel=info
```

The scheduler is responsible for running scheduled tasks.

---

# 20. Daily Reminder Job

The application supports a scheduled reminder job for upcoming treks.

The reminder can contain information such as:

- Trek name
- Trek start date
- Trek location
- Trek instructions
- Other relevant trek information

The notification system can use configured email or Google Chat webhook settings.

The scheduled job runs daily at the configured time.

---

# 21. Monthly Activity Report

The application supports a monthly activity report for the Admin.

The report can contain information such as:

- Number of treks conducted
- Number of participating users
- Popular treks
- Trekking activity statistics
- Other relevant monthly information

The scheduled report is generated on the first day of the month.

Email configuration can be used to send the report to the Admin.

---

# 22. Email Configuration

By default, application email output can be written to:

```text
backend/outbox.log
```

SMTP can be configured using environment variables.

Sensitive SMTP credentials should not be stored directly in the source code.

Example configuration variables may include:

```text
SMTP_HOST
SMTP_PORT
SMTP_USERNAME
SMTP_PASSWORD
SMTP_FROM
```

The exact values depend on the email service being used.

---

# 23. Google Chat Notifications

Google Chat reminders can be enabled using a webhook URL.

Configuration:

```text
GCHAT_WEBHOOK_URL
```

The webhook URL should never be committed to Git.

---

# 24. Booking History Export

Users can export their trekking history as a CSV file.

The export can contain:

```text
User ID
Trek Name
Location
Booking Status
Booking Date
Trek Dates
```

The export functionality is triggered from the User dashboard.

The export can be processed as a background task so that the user interface does not need to wait for a potentially large export operation.

---

# 25. Preventing Overbooking

The application is designed to prevent users from booking a trek when there are no available slots.

The booking process checks:

1. Whether the trek exists.
2. Whether the trek is open for booking.
3. Whether the user has already booked the trek.
4. Whether available slots remain.
5. Whether the booking can be created.

This helps prevent duplicate bookings and overbooking.

---

# 26. Search and Filtering

Trekkers can search and filter available treks.

Supported filtering can include:

- Difficulty
- Location
- Duration

The search functionality helps users find suitable trekking routes without browsing the complete list manually.

Admins can also search relevant users, staff, and treks.

---

# 27. Database

The application uses SQLite as its database.

Database file:

```text
backend/trekking.db
```

The database is created and managed programmatically by the backend application.

The database stores application information such as:

- Users
- Staff
- Treks
- Bookings
- Trek history
- Related application data

The database should not be manually created using a database management application.

---

# 28. Database Models

The main model files are:

```text
backend/models/user.py
backend/models/trek.py
backend/models/booking.py
```

The models represent the main entities of the application and their relationships.

The primary relationships are:

```text
User
 |
 +---- Booking ---- Trek
                       |
                       +---- Staff
```

A user can have multiple bookings.

A trek can have multiple bookings.

A staff member can be assigned to one or more treks depending on the application's assignment rules.

---

# 29. Application Flow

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
     +---- View Bookings
     |
     +---- Reports and Statistics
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
       +---- View Trek Details
       |
       +---- Book Trek
       |
       +---- View Booking
       |
       +---- Trekking History
       |
       +---- Export History
```

---

# 30. API Organization

The Flask API is divided into route modules.

```text
/api/auth/...
/api/admin/...
/api/staff/...
/api/user/...
```

The exact endpoints are implemented in the corresponding route files:

```text
backend/routes/auth.py
backend/routes/admin.py
backend/routes/staff.py
backend/routes/user.py
```

The frontend communicates with these APIs through:

```text
frontend/src/api.js
```

---

# 31. Frontend Routing

Vue Router is used for navigation between application views.

The routing configuration is located at:

```text
frontend/src/router.js
```

The application provides different dashboard views based on the user's role.

---

# 32. Security and Validation

The application uses backend validation in addition to frontend validation.

Important security considerations include:

- Role-based authorization
- Authentication checks
- Password protection
- Input validation
- Booking validation
- Prevention of duplicate bookings
- Prevention of unauthorized staff access
- Environment variables for sensitive credentials

Sensitive values such as passwords, API keys, SMTP credentials, and webhook URLs should not be stored in the Git repository.

---

# 33. Environment Variables

Sensitive configuration should be provided through environment variables.

Examples include:

```text
ADMIN_USERNAME
ADMIN_EMAIL
ADMIN_PASSWORD

SMTP_HOST
SMTP_PORT
SMTP_USERNAME
SMTP_PASSWORD
SMTP_FROM

GCHAT_WEBHOOK_URL
```

Actual credentials should never be placed in this README or committed to Git.

---

# 34. Git and Project Files

The following files and directories should normally be excluded from Git:

```text
backend/venv/
frontend/node_modules/
__pycache__/
*.pyc
.env
```

Sensitive files and credentials must also be excluded.

The README, source code, project configuration, and required project documentation should be included in the project submission.

---

# 35. Testing

The application should be tested for the following scenarios:

### Authentication

- User registration
- User login
- Staff login
- Admin login
- Invalid credentials
- Unauthorized access

### Trek Management

- Create trek
- Update trek
- Change trek status
- Assign staff
- Update available slots

### Booking

- Book an open trek
- Prevent duplicate booking
- Prevent overbooking
- Cancel booking
- View booking history

### Staff

- View assigned treks
- Prevent access to unassigned treks
- Update trek information
- Mark trek as completed

### Background Jobs

- Start Redis
- Start Celery worker
- Start Celery Beat
- Test reminder task
- Test monthly report
- Test booking export

---

# 36. Testing a Celery Job

The daily reminder task can be tested manually with:

```bash
cd backend
python -c "from tasks.jobs import send_daily_reminders as t; print(t())"
```

This allows the task to be checked without waiting for the scheduled execution time.

---

# 37. Running the Complete Application

For a complete local demonstration, the following services should be available:

### Terminal 1 - Redis

Start Redis using the Redis installation available on the local machine.

### Terminal 2 - Flask Backend

```bash
cd backend
python app.py
```

### Terminal 3 - Vue Frontend

```bash
cd frontend
npm run serve
```

### Terminal 4 - Celery Worker

```bash
cd backend
celery -A tasks.jobs.celery worker --loglevel=info --pool=solo
```

### Terminal 5 - Celery Beat

```bash
cd backend
celery -A tasks.jobs.celery beat --loglevel=info
```

Celery-related terminals are required when demonstrating background jobs.

---

# 38. Reports and Statistics

The Admin section provides access to application-level statistics.

Examples include:

- Total number of treks
- Total number of users
- Total number of staff
- Total number of bookings
- Trek participation
- Trek history
- Popular trekking routes

Monthly activity reporting is handled through the background job system.

---

# 39. Responsive Design

The frontend is designed to work on both desktop and mobile screen sizes.

Bootstrap is used for responsive layout and interface styling.

The main dashboards are designed around the requirements of:

- Admin
- Trek Staff
- Trekkers

---

# 40. Important Project Notes

This project is intended to run locally for demonstration and evaluation.

The project should be tested from a clean environment before submission.

Before the final submission:

1. Install backend dependencies.
2. Install frontend dependencies.
3. Verify database creation and initialization.
4. Verify Admin login.
5. Verify Trekker registration.
6. Verify Staff functionality.
7. Verify booking functionality.
8. Verify overbooking prevention.
9. Verify Redis caching.
10. Verify Celery jobs.
11. Verify CSV export.
12. Remove sensitive credentials.
13. Check `.gitignore`.
14. Test the complete application from start to finish.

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

The following parts of the project should be understood before the viva:

- Flask application structure
- Vue.js application structure
- REST API communication
- SQLite database
- Database models and relationships
- Authentication
- Role-based authorization
- Admin functionality
- Staff functionality
- User functionality
- Booking validation
- Prevention of overbooking
- Redis caching
- Celery workers
- Celery scheduled tasks
- CSV export
- Environment variables
- Frontend-backend communication

The project should be capable of being run locally during the demonstration.

---

# 43. Project Submission

The complete project should be submitted according to the project submission instructions.

The submission should contain the required source code and project documentation.

Before creating the final ZIP file, unnecessary generated files should be removed, including:

```text
backend/venv/
frontend/node_modules/
__pycache__/
*.pyc
```

Sensitive credentials, passwords, API keys, SMTP credentials, and webhook URLs must not be included in the submission.

---

# 44. Conclusion

The Trekking Management Application provides a centralized platform for managing trekking activities.

It allows:

- Admins to manage the complete trekking system
- Staff to manage their assigned treks
- Trekkers to discover and book treks
- The system to prevent duplicate bookings and overbooking
- Redis to improve frequently accessed data performance
- Celery to process scheduled and asynchronous tasks
- Users to maintain and export their trekking history

The application is designed as a modular full-stack system that can be demonstrated and operated on a local machine.