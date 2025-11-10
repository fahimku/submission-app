from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Path to CSV file
CSV_FILE = 'submissions.csv'

def initialize_csv():
    """Initialize CSV file with headers if it doesn't exist"""
    if not os.path.exists(CSV_FILE):
        df = pd.DataFrame(columns=['Name', 'Age', 'Timestamp'])
        df.to_csv(CSV_FILE, index=False)

@app.route('/')
def home():
    """Home route with API information"""
    return jsonify({
        'message': 'User Submission API',
        'version': '1.0',
        'endpoints': {
            '/api/submit': 'POST - Submit user data',
            '/api/submissions': 'GET - View all submissions'
        }
    })

@app.route('/api/submit', methods=['POST'])
def submit_data():
    """Endpoint to submit user data"""
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validate required fields
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        name = data.get('name', '').strip()
        age = data.get('age', '')
        
        if not name:
            return jsonify({'error': 'Name is required'}), 400
        
        if not age:
            return jsonify({'error': 'Age is required'}), 400
        
        # Validate age
        try:
            age = int(age)
            if age < 1 or age > 150:
                return jsonify({'error': 'Age must be between 1 and 150'}), 400
        except (ValueError, TypeError):
            return jsonify({'error': 'Age must be a valid number'}), 400
        
        # Add timestamp
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Create new entry
        new_entry = pd.DataFrame([{
            'Name': name,
            'Age': age,
            'Timestamp': timestamp
        }])
        
        # Append to CSV
        if os.path.exists(CSV_FILE):
            df = pd.read_csv(CSV_FILE)
            df = pd.concat([df, new_entry], ignore_index=True)
        else:
            df = new_entry
        
        df.to_csv(CSV_FILE, index=False)
        
        return jsonify({
            'message': 'Data submitted successfully',
            'data': {
                'name': name,
                'age': age,
                'timestamp': timestamp
            }
        }), 201
        
    except Exception as e:
        return jsonify({'error': f'Internal server error: {str(e)}'}), 500

@app.route('/api/submissions', methods=['GET'])
def get_submissions():
    """Endpoint to view all submissions"""
    try:
        if not os.path.exists(CSV_FILE):
            return jsonify({'submissions': [], 'count': 0})
        
        df = pd.read_csv(CSV_FILE)
        submissions = df.to_dict('records')
        
        return jsonify({
            'submissions': submissions,
            'count': len(submissions)
        })
        
    except Exception as e:
        return jsonify({'error': f'Internal server error: {str(e)}'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    initialize_csv()
    app.run(debug=True, host='0.0.0.0', port=5000)

