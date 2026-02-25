# WebXpert - AI-Powered Website Generator

WebXpert is a production-ready AI-powered website generator platform. Describe your website idea and WebXpert will generate a complete, downloadable codebase instantly.

---

## 🚀 Tech Stack

| Layer      | Technology                  |
|------------|-----------------------------|
| Frontend   | React.js (CRA)              |
| Backend    | Django + Django REST Framework |
| Database   | PostgreSQL                  |
| Auth       | JWT (SimpleJWT)             |

---

## 📁 Project Structure

```
weXpert1/
├── frontend/          # React application
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── context/
│   │   ├── services/
│   │   └── styles/
│   └── public/
├── backend/           # Django application
│   ├── core/          # Main Django app
│   ├── backend/       # Django project settings
│   ├── requirements.txt
│   └── manage.py
└── README.md
```

---

## ⚙️ Setup Instructions

### Prerequisites
- Node.js >= 16
- Python >= 3.10
- PostgreSQL >= 14

---

### 1. Clone and Navigate

```bash
cd weXpert1
```

---

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Configure environment
copy .env.example .env      # Windows
# cp .env.example .env      # Mac/Linux
# Edit .env with your DB credentials

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start server
python manage.py runserver
```

Backend runs at: http://localhost:8000

---

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
copy .env.example .env      # Windows
# cp .env.example .env      # Mac/Linux

# Start development server
npm start
```

Frontend runs at: http://localhost:3000

---

## 🔐 Environment Variables

### Backend (`backend/.env`)
```
SECRET_KEY=your-django-secret-key
DEBUG=True
DB_NAME=wexpert_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

### Frontend (`frontend/.env`)
```
REACT_APP_API_URL=http://localhost:8000/api
```

---

## 🛣️ API Endpoints

| Method | Endpoint                        | Description            |
|--------|---------------------------------|------------------------|
| POST   | /api/auth/register/             | Register new user      |
| POST   | /api/auth/login/                | Login & get JWT tokens |
| POST   | /api/auth/token/refresh/        | Refresh access token   |
| GET    | /api/projects/                  | Get user's projects    |
| POST   | /api/projects/                  | Create new project     |
| GET    | /api/projects/:id/              | Get project detail     |
| PUT    | /api/projects/:id/              | Update project         |
| DELETE | /api/projects/:id/              | Delete project         |
| POST   | /api/projects/:id/generate/     | Generate project code  |
| GET    | /api/projects/:id/download/     | Download project ZIP   |
| GET    | /api/team-members/              | Get team members       |
| POST   | /api/team-members/              | Add team member        |

---

## 🧠 Features

- **AI Website Generation** – Describe your site, get full code
- **Multi-step creation wizard** – Prompt → Name → Tech stack → Generate
- **Project dashboard** – View, manage, and search all projects
- **Template library** – E-commerce, Portfolio, Blog, SaaS
- **Code preview** – View folder structure and code in browser
- **ZIP download** – Download ready-to-run project
- **Team collaboration** – Add team members to projects
- **JWT Authentication** – Secure login/register with modals

---

## 📄 License

MIT © 2026 WebXpert Team
