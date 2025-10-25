"""
AI Crop Price Prediction System (Tanzania Edition)
Main Flask Application

This is the main backend application that serves the web interface
and provides API endpoints for crop price predictions.
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import pandas as pd
import numpy as np
import joblib
import os
from datetime import datetime
import sqlite3
from werkzeug.utils import secure_filename
import json

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'csv'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Database setup
def init_db():
    """Initialize the SQLite database with required tables"""
    conn = sqlite3.connect('crop_predictions.db')
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS historical_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            region TEXT,
            crop TEXT,
            price REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            crop TEXT,
            region TEXT,
            month TEXT,
            predicted_price REAL,
            confidence REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def allowed_file(filename):
    """Check if uploaded file has allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def load_model():
    """Load the trained ML model"""
    try:
        model = joblib.load('models/crop_price_model.pkl')
        return model
    except FileNotFoundError:
        return None

def preprocess_data(crop, region, month):
    """Preprocess input data for prediction"""
    try:
        # Load saved encoders
        region_encoder = joblib.load('models/region_encoder.pkl')
        crop_encoder = joblib.load('models/crop_encoder.pkl')
        scaler = joblib.load('models/scaler.pkl')
        
        # Convert month to number
        month_mapping = {
            'January': 1, 'February': 2, 'March': 3, 'April': 4,
            'May': 5, 'June': 6, 'July': 7, 'August': 8,
            'September': 9, 'October': 10, 'November': 11, 'December': 12
        }
        
        # Create feature vector with current date
        from datetime import datetime
        current_date = datetime.now()
        
        features = np.array([
            current_date.year,
            month_mapping.get(month, 1),
            current_date.day,
            region_encoder.transform([region])[0],
            crop_encoder.transform([crop])[0]
        ]).reshape(1, -1)
        
        # Scale features
        features_scaled = scaler.transform(features)
        
        return features_scaled
        
    except Exception as e:
        print(f"Error in preprocessing: {e}")
        # Fallback to simple encoding
        month_mapping = {
            'January': 1, 'February': 2, 'March': 3, 'April': 4,
            'May': 5, 'June': 6, 'July': 7, 'August': 8,
            'September': 9, 'October': 10, 'November': 11, 'December': 12
        }
        
        region_mapping = {
            'Arusha': 1, 'Dodoma': 2, 'Mbeya': 3, 'Mwanza': 4,
            'Dar es Salaam': 5, 'Tanga': 6, 'Morogoro': 7, 'Iringa': 8
        }
        
        crop_mapping = {
            'maize': 1, 'rice': 2, 'beans': 3, 'sunflower': 4,
            'wheat': 5, 'sorghum': 6, 'millet': 7, 'groundnuts': 8
        }
        
        features = np.array([
            current_date.year,
            month_mapping.get(month, 1),
            current_date.day,
            region_mapping.get(region, 1),
            crop_mapping.get(crop.lower(), 1)
        ]).reshape(1, -1)
        
        return features

@app.route('/')
def home():
    """Homepage with system introduction"""
    return render_template('home.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload_data():
    """Handle CSV file uploads for historical data"""
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('Hakuna faili lilichaguliwa (No file selected)', 'error')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('Hakuna faili lilichaguliwa (No file selected)', 'error')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            try:
                # Read and process CSV
                df = pd.read_csv(filepath)
                
                # Validate required columns
                required_columns = ['Date', 'Region', 'Crop', 'Price']
                if not all(col in df.columns for col in required_columns):
                    flash('Faili lazima liwe na safu: Date, Region, Crop, Price', 'error')
                    return redirect(request.url)
                
                # Store in database
                conn = sqlite3.connect('crop_predictions.db')
                cursor = conn.cursor()
                
                for _, row in df.iterrows():
                    cursor.execute('''
                        INSERT INTO historical_data (date, region, crop, price)
                        VALUES (?, ?, ?, ?)
                    ''', (row['Date'], row['Region'], row['Crop'], row['Price']))
                
                conn.commit()
                conn.close()
                
                flash(f'Data imehifadhiwa kwa mafanikio! ({len(df)} records saved)', 'success')
                return redirect(url_for('upload_data'))
                
            except Exception as e:
                flash(f'Hitilafu katika kusoma faili: {str(e)}', 'error')
                return redirect(request.url)
    
    # Get recent data for display
    conn = sqlite3.connect('crop_predictions.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM historical_data ORDER BY created_at DESC LIMIT 10')
    data = cursor.fetchall()
    conn.close()
    
    return render_template('upload.html', data=data)

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    """Handle crop price predictions"""
    if request.method == 'POST':
        crop = request.form.get('crop')
        region = request.form.get('region')
        month = request.form.get('month')
        
        print(f"Prediction request: crop={crop}, region={region}, month={month}")
        
        if not all([crop, region, month]):
            flash('Tafadhali jaza sehemu zote (Please fill all fields)', 'error')
            return redirect(url_for('predict'))
        
        # Load model
        model = load_model()
        if model is None:
            flash('Model haijafundishwa bado (Model not trained yet)', 'error')
            return redirect(url_for('predict'))
        
        try:
            # Preprocess data
            features = preprocess_data(crop, region, month)
            print(f"Features: {features}")
            
            # Make prediction
            predicted_price = model.predict(features)[0]
            confidence = 85.0  # Simplified confidence score
            
            print(f"Predicted price: {predicted_price}")
            
            # Store prediction in database
            conn = sqlite3.connect('crop_predictions.db')
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO predictions (crop, region, month, predicted_price, confidence)
                VALUES (?, ?, ?, ?, ?)
            ''', (crop, region, month, predicted_price, confidence))
            conn.commit()
            conn.close()
            
            # Format result
            result = {
                'crop': crop,
                'region': region,
                'month': month,
                'predicted_price': round(predicted_price, 2),
                'confidence': confidence
            }
            
            print(f"Result: {result}")
            return render_template('predict.html', result=result)
            
        except Exception as e:
            print(f"Error in prediction: {str(e)}")
            flash(f'Hitilafu katika utabiri: {str(e)}', 'error')
            return redirect(url_for('predict'))
    
    return render_template('predict.html', result=None)

@app.route('/api/predict')
def api_predict():
    """API endpoint for predictions"""
    crop = request.args.get('crop')
    region = request.args.get('region')
    month = request.args.get('month')
    
    if not all([crop, region, month]):
        return jsonify({'error': 'Missing required parameters'}), 400
    
    model = load_model()
    if model is None:
        return jsonify({'error': 'Model not available'}), 500
    
    try:
        features = preprocess_data(crop, region, month)
        predicted_price = model.predict(features)[0]
        
        return jsonify({
            'crop': crop,
            'region': region,
            'month': month,
            'predicted_price': round(predicted_price, 2),
            'confidence': 85.0
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/train_model')
def train_model():
    """Train the ML model with historical data"""
    try:
        # Check if there's data in the database first
        conn = sqlite3.connect('crop_predictions.db')
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM historical_data')
        count = cursor.fetchone()[0]
        conn.close()
        
        if count == 0:
            flash('Hakuna data ya kufundisha model. Tafadhali pakia data kwanza. (No data to train model. Please upload data first)', 'error')
            return redirect(url_for('upload_data'))
        
        # Import training function
        from model_training import train_crop_price_model
        
        # Train model
        success = train_crop_price_model()
        
        if success:
            flash('Model imefundishwa kwa mafanikio! (Model trained successfully)', 'success')
        else:
            flash('Hitilafu katika kufundisha model. Hakuna data ya kutosha au data si sahihi. (Error training model. Not enough data or invalid data)', 'error')
            
    except Exception as e:
        flash(f'Hitilafu: {str(e)}', 'error')
    
    return redirect(url_for('home'))

@app.route('/data')
def view_data():
    """View historical data"""
    conn = sqlite3.connect('crop_predictions.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM historical_data ORDER BY created_at DESC LIMIT 100')
    data = cursor.fetchall()
    
    conn.close()
    
    return render_template('data.html', data=data)

@app.route('/test_model')
def test_model():
    """Test the model with sample data"""
    try:
        model = load_model()
        if model is None:
            return jsonify({'error': 'Model not found'})
        
        # Test with sample data
        features = preprocess_data('maize', 'Arusha', 'December')
        prediction = model.predict(features)[0]
        
        return jsonify({
            'status': 'success',
            'prediction': float(prediction),
            'features': features.tolist()
        })
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    # Initialize database
    init_db()
    
    # Run the application
    app.run(debug=True, host='0.0.0.0', port=5000)
