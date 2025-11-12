# 📝 User Submission App

A full-stack application for collecting user information (Name & Age).

## 🚀 Live Demo

- **Frontend**: [Your Cloudflare URL]
- **Backend API**: [Your PythonAnywhere URL]

## 🛠️ Tech Stack

- **Frontend**: React + Vite → Cloudflare Pages
- **Backend**: Flask + Pandas → PythonAnywhere
- **Storage**: CSV file

## ✨ Features

- Beautiful, responsive form
- Real-time validation
- RESTful API
- CSV data storage with timestamps
- CORS enabled

## 🏃 Quick Start

### Run Locally

**Backend:**
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python app.py
```

**Frontend:**
```bash
cd frontend
pnpm install
pnpm dev
```

## 📡 API Endpoints

- `POST /api/submit` - Submit form data
- `GET /api/submissions` - View all submissions
- `GET /api/health` - Health check

## 🧪 Test

1. Visit frontend URL
2. Fill Name and Age
3. Click Submit
4. View data: `/api/submissions`

## 📚 Documentation

- Full docs: [README.md](README.md)
- Deployment: [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
- Architecture: [docs/MINDMAP.md](docs/MINDMAP.md)

## 👨‍💻 Built With

- Cursor AI
- React 18
- Flask 3.0
- Pandas 2.1

---

**Submission Date**: November 10, 2025

