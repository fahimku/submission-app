# 📝 User Submission Application

A full-stack web application for collecting and storing user information (Name and Age). Built with React frontend deployed on Cloudflare Pages and Flask backend deployed on PythonAnywhere.

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    USER SUBMISSION APP                       │
└─────────────────────────────────────────────────────────────┘

┌──────────────────┐         ┌──────────────────┐
│    FRONTEND      │         │     BACKEND      │
│  (React + Vite)  │ ◄─────► │  (Flask + Pandas)│
│                  │  HTTPS  │                  │
│  Cloudflare Pages│         │  PythonAnywhere  │
└──────────────────┘         └──────────────────┘
         │                            │
         │                            ▼
         │                   ┌──────────────────┐
         │                   │   submissions.csv│
         │                   │  (Pandas Storage)│
         └──────────────────►└──────────────────┘
                Display Feedback
```

## 📋 Project Structure

```
submission-app/
├── frontend/                 # React frontend application
│   ├── src/
│   │   ├── App.jsx          # Main form component
│   │   ├── App.css          # Styling
│   │   ├── main.jsx         # Entry point
│   │   └── index.css        # Global styles
│   ├── index.html
│   ├── vite.config.js       # Vite configuration
│   ├── package.json
│   └── README.md            # Frontend deployment guide
│
├── backend/                  # Flask API
│   ├── app.py               # Main Flask application
│   ├── wsgi.py              # WSGI entry point for PythonAnywhere
│   ├── requirements.txt     # Python dependencies
│   ├── test_api.py          # API testing script
│   └── README.md            # Backend deployment guide
│
├── docs/
│   └── MINDMAP.md           # Project planning and architecture
│
└── README.md                # This file
```

## ✨ Features

### Frontend
- 🎨 Beautiful gradient UI with animations
- 📱 Fully responsive design
- ⚡ Lightning-fast Vite build
- 🎯 Real-time form validation
- ✅ Success/Error feedback
- 🔄 Loading states

### Backend
- 🚀 RESTful API with Flask
- 📊 CSV data storage using Pandas
- 🔒 Input validation and error handling
- 🌐 CORS enabled for cross-origin requests
- ⏰ Automatic timestamp tracking
- 💚 Health check endpoint

## 🚀 Quick Start

### Frontend Setup

```bash
cd frontend
pnpm install
pnpm dev
```

Visit `http://localhost:5173`

### Backend Setup

```bash
cd backend
python -m venv venv

# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
python app.py
```

API runs on `http://localhost:5000`

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| POST | `/api/submit` | Submit form data |
| GET | `/api/submissions` | View all submissions |
| GET | `/api/health` | Health check |

### Example API Usage

```bash
# Submit data
curl -X POST http://localhost:5000/api/submit \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","age":25}'

# View all submissions
curl http://localhost:5000/api/submissions
```

## ☁️ Deployment

### Frontend → Cloudflare Pages

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-repo-url>
   git push -u origin master
   ```

2. **Deploy on Cloudflare**
   - Go to [Cloudflare Dashboard](https://dash.cloudflare.com/)
   - Navigate to **Workers & Pages** → **Create application** → **Pages**
   - Connect to Git and select your repository
   - Build settings:
     - **Build command**: `pnpm build`
     - **Build output directory**: `dist`
     - **Root directory**: `frontend`
   - Add environment variable: `VITE_API_URL` = your PythonAnywhere URL
   - Deploy! 🚀

### Backend → PythonAnywhere

1. **Create Account**
   - Sign up at [PythonAnywhere](https://www.pythonanywhere.com/)

2. **Upload Code**
   ```bash
   # In PythonAnywhere Bash console
   git clone <your-repo-url>
   cd <your-repo>/backend
   ```

3. **Setup Virtual Environment**
   ```bash
   mkvirtualenv --python=/usr/bin/python3.10 myenv
   pip install -r requirements.txt
   ```

4. **Configure Web App**
   - Go to **Web** tab → **Add a new web app**
   - Choose **Manual configuration** → **Python 3.10**
   - Configure WSGI file (see `backend/README.md` for details)
   - Set virtual environment path
   - Reload the app

5. **Update Frontend**
   - Update `.env` in frontend with your PythonAnywhere URL:
     ```
     VITE_API_URL=https://yourusername.pythonanywhere.com/api/submit
     ```
   - Redeploy frontend

## 🧪 Testing

### Test Backend API
```bash
cd backend
python test_api.py
```

### Manual Testing
1. Start both frontend and backend locally
2. Open `http://localhost:5173`
3. Fill out the form and submit
4. Check `backend/submissions.csv` for saved data

## 📊 Data Storage

Data is stored in CSV format with the following structure:

| Name | Age | Timestamp |
|------|-----|-----------|
| John Doe | 25 | 2025-11-10 14:30:00 |

## 🔧 Environment Variables

### Frontend (.env)
```
VITE_API_URL=http://localhost:5000/api/submit
```

### Backend
No environment variables required for basic setup.

## 🛠️ Tech Stack

### Frontend
- **React 18** - UI library
- **Vite** - Build tool
- **CSS3** - Styling with gradients and animations

### Backend
- **Flask 3.0** - Web framework
- **Pandas 2.1** - Data manipulation and CSV storage
- **Flask-CORS** - Cross-origin resource sharing

### Deployment
- **Cloudflare Pages** - Frontend hosting
- **PythonAnywhere** - Backend hosting

## 📝 Notes

- Free tier of PythonAnywhere has some limitations (3-month inactivity logout)
- Cloudflare Pages provides unlimited bandwidth
- CSV storage is suitable for small-scale applications
- For production, consider using a proper database

## 🔒 Security Considerations

For production deployment, consider:
- Adding authentication/authorization
- Implementing rate limiting
- Input sanitization (already included)
- HTTPS enforcement (automatic on both platforms)
- Database instead of CSV for larger scale

## 🤝 Contributing

Feel free to fork this project and submit pull requests!

## 📄 License

MIT License - feel free to use this project for learning and development.

## 🆘 Troubleshooting

### CORS Issues
- Ensure Flask-CORS is installed and configured
- Check that `VITE_API_URL` points to the correct backend

### PythonAnywhere Issues
- Verify virtual environment path is set correctly
- Check WSGI configuration
- Ensure all dependencies are installed
- Check error logs in PythonAnywhere console

### Cloudflare Pages Issues
- Verify build command and output directory
- Check environment variables are set
- Ensure `pnpm` is available (Cloudflare supports it by default)

## 📚 Additional Resources

- [Frontend Deployment Guide](./frontend/README.md)
- [Backend Deployment Guide](./backend/README.md)
- [Project Mind Map](./docs/MINDMAP.md)

---

**Built with ❤️ for learning full-stack development**

