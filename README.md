# TaskFlow API

A REST API for task management built with Django & Django REST Framework.

## Features

- JWT Authentication (Register, Login, Profile)
- Organizations with Invite Code System
- Role-Based Permissions (Owner, Manager, Member)
- Projects Management
- Tasks with Status & Priority
- Comments on Tasks
- Filtering, Search & Ordering
- Swagger API Documentation

## Tech Stack

- Python 3.x
- Django
- Django REST Framework
- Simple JWT
- PostgreSQL
- drf-spectacular (Swagger)

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/codewithahmad23/taskflow-api.git
cd taskflow-api
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create .env file
```bash
SECRET_KEY=your-secret-key
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3
```

### 5. Run migrations
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## API Endpoints

### Auth
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/auth/register/ | Register new user |
| POST | /api/auth/login/ | Login & get token |
| GET | /api/auth/profile/ | Get profile |
| POST | /api/auth/change-password/ | Change password |

### Organizations
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/organizations/ | List organizations |
| POST | /api/organizations/ | Create organization |
| GET | /api/organizations/1/ | Organization detail |
| PATCH | /api/organizations/1/ | Update organization |
| DELETE | /api/organizations/1/ | Delete organization |
| POST | /api/organizations/join/ | Join via invite code |
| GET | /api/organizations/1/members/ | List members |
| PATCH | /api/organizations/1/members/2/role/ | Update member role |
| DELETE | /api/organizations/1/members/2/remove/ | Remove member |

### Projects
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/projects/ | List projects |
| POST | /api/projects/ | Create project |
| GET | /api/projects/1/ | Project detail |
| PATCH | /api/projects/1/ | Update project |
| DELETE | /api/projects/1/ | Delete project |

### Tasks
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/tasks/ | List tasks |
| POST | /api/tasks/ | Create task |
| GET | /api/tasks/1/ | Task detail + comments |
| PATCH | /api/tasks/1/ | Update task |
| DELETE | /api/tasks/1/ | Delete task |
| POST | /api/tasks/1/comments/ | Add comment |
| DELETE | /api/tasks/1/comments/1/ | Delete comment |

### Filtering & Search