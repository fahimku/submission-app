# 🚀 Complete Deployment Guide

This guide walks you through deploying your User Submission App from start to finish.

---

## 📋 Prerequisites

- [ ] Git installed on your machine
- [ ] GitHub account
- [ ] Cloudflare account (free)
- [ ] PythonAnywhere account (free)
- [ ] Node.js and pnpm installed (for local testing)
- [ ] Python 3.10+ installed (for local testing)

---

## PART 1: Prepare Your Code

### Step 1: Initialize Git Repository

```bash
# Navigate to your project directory
cd submission-app

# Initialize git
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Full-stack submission app"
```

### Step 2: Push to GitHub

```bash
# Create a new repository on GitHub (via web interface)
# Then connect your local repo:

git remote add origin https://github.com/yourusername/submission-app.git
git branch -M main
git push -u origin main
```

---

## PART 2: Deploy Backend (PythonAnywhere)

### Step 1: Create PythonAnywhere Account

1. Go to https://www.pythonanywhere.com/
2. Click "Start running Python online in less than a minute!"
3. Sign up for a **Beginner account** (FREE)
4. Verify your email

### Step 2: Upload Your Code

**Option A: Using Git (Recommended)**

1. Open a **Bash console** from your PythonAnywhere dashboard
2. Clone your repository:
   ```bash
   git clone https://github.com/yourusername/submission-app.git
   cd submission-app/backend
   ```

**Option B: Manual Upload**

1. Go to the **Files** tab
2. Navigate to `/home/yourusername/`
3. Create a folder called `submission-app`
4. Upload all files from the `backend/` directory

### Step 3: Set Up Virtual Environment

In the PythonAnywhere Bash console:

```bash
# Navigate to backend directory
cd ~/submission-app/backend

# Create virtual environment
mkvirtualenv --python=/usr/bin/python3.10 submission-env

# Install dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

### Step 4: Configure Web App

1. Go to the **Web** tab in PythonAnywhere
2. Click **Add a new web app**
3. Choose **Manual configuration**
4. Select **Python 3.10**
5. Click **Next**

### Step 5: Configure WSGI File

1. In the Web tab, find the **Code** section
2. Click on the WSGI configuration file link (e.g., `/var/www/yourusername_pythonanywhere_com_wsgi.py`)
3. **Delete everything** in that file
4. Replace with this code:

```python
import sys
import os

# Add your project directory to the sys.path
project_home = '/home/yourusername/submission-app/backend'
if project_home not in sys.path:
    sys.path = [project_home] + sys.path

# Set environment variable for production
os.environ['FLASK_ENV'] = 'production'

# Import Flask app
from app import app as application
from app import initialize_csv

# Initialize CSV on startup
initialize_csv()
```

**⚠️ IMPORTANT:** Replace `yourusername` with your actual PythonAnywhere username!

### Step 6: Set Virtual Environment Path

1. In the Web tab, find the **Virtualenv** section
2. Enter the path to your virtual environment:
   ```
   /home/yourusername/.virtualenvs/submission-env
   ```
3. **⚠️ Replace `yourusername` with your actual username!**

### Step 7: Set Working Directory

1. In the Web tab, find the **Code** section
2. Set **Source code** to: `/home/yourusername/submission-app/backend`
3. Set **Working directory** to: `/home/yourusername/submission-app/backend`

### Step 8: Reload and Test

1. Scroll to the top of the Web tab
2. Click the big green **Reload** button
3. Click on your app URL (e.g., `https://yourusername.pythonanywhere.com`)
4. You should see the API information page!

### Step 9: Test API Endpoints

```bash
# Test health endpoint
curl https://yourusername.pythonanywhere.com/api/health

# Test submission endpoint
curl -X POST https://yourusername.pythonanywhere.com/api/submit \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","age":25}'

# View submissions
curl https://yourusername.pythonanywhere.com/api/submissions
```

✅ **Backend is now live!** Save your API URL: `https://yourusername.pythonanywhere.com`

---

## PART 3: Deploy Frontend (Cloudflare Pages)

### Step 1: Create Cloudflare Account

1. Go to https://dash.cloudflare.com/sign-up
2. Sign up for a free account
3. Verify your email

### Step 2: Create New Pages Project

1. Log in to Cloudflare Dashboard
2. Click on **Workers & Pages** in the left sidebar
3. Click **Create application**
4. Click **Pages** tab
5. Click **Connect to Git**

### Step 3: Connect GitHub Repository

1. Click **Connect GitHub** (you may need to authorize Cloudflare)
2. Select your repository (`submission-app`)
3. Click **Begin setup**

### Step 4: Configure Build Settings

Fill in the following settings:

- **Project name**: `submission-form` (or your preferred name)
- **Production branch**: `main`
- **Framework preset**: `Vite`
- **Build command**: `pnpm build`
- **Build output directory**: `dist`
- **Root directory**: `frontend`

### Step 5: Add Environment Variables

1. Scroll down to **Environment variables**
2. Click **Add variable**
3. Add:
   - **Variable name**: `VITE_API_URL`
   - **Value**: `https://yourusername.pythonanywhere.com/api/submit`
   - **⚠️ Replace with YOUR PythonAnywhere URL!**

### Step 6: Deploy

1. Click **Save and Deploy**
2. Wait for the build to complete (usually 1-2 minutes)
3. You'll see a success message with your URL!

### Step 7: Test Your App

1. Click on the deployment URL (e.g., `https://submission-form.pages.dev`)
2. You should see your beautiful form!
3. Try submitting data:
   - Enter a name
   - Enter an age
   - Click Submit
4. You should see a success message! ✅

### Step 8: Verify Data Was Saved

Check your PythonAnywhere backend:

```bash
curl https://yourusername.pythonanywhere.com/api/submissions
```

You should see your submitted data!

✅ **Frontend is now live!** Your app is fully deployed!

---

## PART 4: Custom Domain (Optional)

### Add Custom Domain to Cloudflare Pages

1. Go to your Pages project settings
2. Click **Custom domains**
3. Click **Set up a custom domain**
4. Follow the instructions to add your domain
5. Cloudflare will automatically provision SSL certificate

---

## 🎉 Congratulations!

Your full-stack app is now live on the internet!

- 🎨 **Frontend**: `https://your-app.pages.dev`
- 🚀 **Backend**: `https://yourusername.pythonanywhere.com`

---

## 📊 Verify Everything Works

### Complete End-to-End Test

1. ✅ Open your Cloudflare Pages URL
2. ✅ Fill out the form (Name and Age)
3. ✅ Click Submit
4. ✅ See success message
5. ✅ Check backend API: `https://yourusername.pythonanywhere.com/api/submissions`
6. ✅ Verify your data is saved in the response

---

## 🔧 Troubleshooting

### Frontend Issues

**Problem**: "Failed to fetch" error when submitting

**Solutions**:
- Check that `VITE_API_URL` environment variable is set correctly in Cloudflare
- Verify your PythonAnywhere URL is correct
- Make sure backend is running (visit the URL directly)
- Check browser console for CORS errors

**Problem**: Build fails on Cloudflare

**Solutions**:
- Verify build command is `pnpm build`
- Check that root directory is set to `frontend`
- Look at build logs for specific errors
- Make sure `package.json` is valid

### Backend Issues

**Problem**: 500 Internal Server Error

**Solutions**:
- Check error logs in PythonAnywhere:
  - Web tab → Log files → Error log
- Verify WSGI file path is correct
- Check that virtual environment is activated
- Make sure all dependencies are installed

**Problem**: WSGI configuration not working

**Solutions**:
- Double-check the username in paths
- Verify `project_home` path exists
- Check that `app.py` is in the correct directory
- Reload the web app after any changes

**Problem**: CSV file not being created

**Solutions**:
- Check file permissions in PythonAnywhere
- Verify working directory is set correctly
- Check error logs for permission issues
- Try creating the file manually via Bash console

### CORS Issues

**Problem**: Cross-Origin Request Blocked

**Solutions**:
- Verify `flask-cors` is installed: `pip list | grep -i cors`
- Check that `CORS(app)` is in `app.py`
- Restart the web app (Reload button)
- Clear browser cache

---

## 🔄 Making Updates

### Update Frontend

```bash
# Make your changes locally
cd frontend
# ... edit files ...

# Commit and push
git add .
git commit -m "Update frontend"
git push origin main

# Cloudflare Pages will automatically rebuild and deploy!
```

### Update Backend

```bash
# Make your changes locally
cd backend
# ... edit files ...

# Commit and push
git add .
git commit -m "Update backend"
git push origin main

# On PythonAnywhere:
# 1. Open Bash console
cd ~/submission-app/backend
git pull origin main
# If requirements changed:
pip install -r requirements.txt
# 2. Go to Web tab and click Reload
```

---

## 📈 Monitoring & Maintenance

### Check Backend Status

- Visit: `https://yourusername.pythonanywhere.com/api/health`
- Should return: `{"status": "healthy", "timestamp": "..."}`

### View Submissions

- Visit: `https://yourusername.pythonanywhere.com/api/submissions`
- Shows all submitted data

### PythonAnywhere Free Tier Notes

- Your app sleeps after 3 months of inactivity
- Daily CPU quota: 100 seconds
- Storage: 512 MB
- One web app allowed

### Cloudflare Pages Free Tier

- Unlimited bandwidth
- Unlimited requests
- 500 builds per month
- 100 GB/month bandwidth

---

## 🎯 Next Steps

Consider adding:
- [ ] Database instead of CSV (PostgreSQL, MongoDB)
- [ ] User authentication
- [ ] Email notifications
- [ ] Data export feature
- [ ] Admin dashboard
- [ ] Rate limiting
- [ ] Analytics tracking
- [ ] Automated backups

---

## 📚 Resources

- **Frontend**: [frontend/README.md](frontend/README.md)
- **Backend**: [backend/README.md](backend/README.md)
- **Architecture**: [docs/MINDMAP.md](docs/MINDMAP.md)
- **Cloudflare Docs**: https://developers.cloudflare.com/pages/
- **PythonAnywhere Help**: https://help.pythonanywhere.com/

---

**Happy Deploying! 🚀**

If you run into issues, check the troubleshooting section or refer to the platform-specific documentation.

