"""
WSGI entry point for PythonAnywhere deployment
"""
from app import app

# Initialize CSV on startup
from app import initialize_csv
initialize_csv()

if __name__ == "__main__":
    app.run()

