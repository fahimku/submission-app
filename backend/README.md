# Backend - Flask API

A Flask API that receives form submissions and saves them to CSV using Pandas.

## 🚀 Local Development

### Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Run the API

```bash
python app.py
```

The API will run on `http://localhost:5000`

## 📡 API Endpoints

### POST `/api/submit`
Submit user data (Name and Age)

**Request Body:**
```json
{
  "name": "John Doe",
  "age": 25
}
```

**Response:**
```json
{
  "message": "Data submitted successfully",
  "data": {
    "name": "John Doe",
    "age": 25,
    "timestamp": "2025-11-10 14:30:00"
  }
}
```

### GET `/api/submissions`
View all submissions

**Response:**
```json
{
  "submissions": [
    {
      "Name": "John Doe",
      "Age": 25,
      "Timestamp": "2025-11-10 14:30:00"
    }
  ],
  "count": 1
}
```

### GET `/api/health`
Health check endpoint

## ☁️ Deploy to PythonAnywhere

### Step 1: Create Account
1. Go to [PythonAnywhere](https://www.pythonanywhere.com/)
2. Sign up for a free account

### Step 2: Upload Code
1. Open a **Bash console** from the dashboard
2. Clone your repository or upload files:
```bash
git clone <your-repo-url>
cd <your-repo-name>/backend
```

Or manually upload files via the **Files** tab.

### Step 3: Set Up Virtual Environment
```bash
mkvirtualenv --python=/usr/bin/python3.10 myenv
pip install -r requirements.txt
```

### Step 4: Configure Web App
1. Go to **Web** tab → **Add a new web app**
2. Choose **Manual configuration** → **Python 3.10**
3. Set the **Source code** directory to your backend folder
4. Set the **Working directory** to your backend folder

### Step 5: Configure WSGI File
Click on the WSGI configuration file link and replace its contents with:

```python
import sys
import os

# Add your project directory to the sys.path
project_home = '/home/yourusername/yourproject/backend'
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

### Step 6: Set Virtual Environment
In the Web tab, set the path to your virtual environment:
```
/home/yourusername/.virtualenvs/myenv
```

### Step 7: Reload and Test
1. Click the **Reload** button
2. Visit your app at `https://yourusername.pythonanywhere.com`

### Step 8: Enable HTTPS
- PythonAnywhere provides free HTTPS automatically
- Your API will be available at `https://yourusername.pythonanywhere.com`

## 📝 Data Storage

- Data is stored in `submissions.csv` using Pandas
- CSV format: `Name, Age, Timestamp`
- The CSV file is created automatically on first run

## 🔒 Security Notes

For production:
- Consider adding authentication
- Implement rate limiting
- Add input sanitization
- Use environment variables for sensitive data

## 🧪 Testing

Test the API using curl:

```bash
# Submit data
curl -X POST http://localhost:5000/api/submit \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","age":25}'

# View submissions
curl http://localhost:5000/api/submissions

# Health check
curl http://localhost:5000/api/health
```

