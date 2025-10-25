"""
AI Crop Price Prediction Model Training
This module handles the training of machine learning models for crop price prediction.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import sqlite3
import os
import json
from datetime import datetime

def load_historical_data():
    """Load historical data from the database"""
    conn = sqlite3.connect('crop_predictions.db')
    
    try:
        # Load data from database
        df = pd.read_sql_query('SELECT * FROM historical_data', conn)
        conn.close()
        
        if df.empty:
            print("No historical data found. Please upload data first.")
            return None
        
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        conn.close()
        return None

def preprocess_data(df):
    """Preprocess the data for training"""
    print("Preprocessing data...")
    
    # Convert date to datetime and extract features
    df['date'] = pd.to_datetime(df['date'])
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['day'] = df['date'].dt.day
    
    # Encode categorical variables
    le_region = LabelEncoder()
    le_crop = LabelEncoder()
    
    df['region_encoded'] = le_region.fit_transform(df['region'])
    df['crop_encoded'] = le_crop.fit_transform(df['crop'])
    
    # Create feature matrix
    features = ['year', 'month', 'day', 'region_encoded', 'crop_encoded']
    X = df[features]
    y = df['price']
    
    # Handle missing values
    X = X.fillna(X.mean())
    y = y.fillna(y.mean())
    
    # Save encoders for later use
    joblib.dump(le_region, 'models/region_encoder.pkl')
    joblib.dump(le_crop, 'models/crop_encoder.pkl')
    
    return X, y, le_region, le_crop

def train_models(X, y):
    """Train multiple models and select the best one"""
    print("Training models...")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Save scaler
    joblib.dump(scaler, 'models/scaler.pkl')
    
    # Initialize models
    models = {
        'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
        'Linear Regression': LinearRegression()
    }
    
    best_model = None
    best_score = -np.inf
    best_name = ""
    
    # Train and evaluate models
    for name, model in models.items():
        print(f"Training {name}...")
        
        if name == 'Linear Regression':
            model.fit(X_train_scaled, y_train)
            y_pred = model.predict(X_test_scaled)
        else:
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
        
        # Calculate metrics
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        print(f"{name} - MSE: {mse:.2f}, R²: {r2:.2f}")
        
        if r2 > best_score:
            best_score = r2
            best_model = model
            best_name = name
    
    print(f"Best model: {best_name} with R² score: {best_score:.2f}")
    
    return best_model, best_name

def save_model(model, model_name):
    """Save the trained model"""
    os.makedirs('models', exist_ok=True)
    
    model_path = 'models/crop_price_model.pkl'
    joblib.dump(model, model_path)
    
    # Save model metadata
    metadata = {
        'model_name': model_name,
        'trained_at': datetime.now().isoformat(),
        'model_path': model_path
    }
    
    with open('models/model_metadata.json', 'w') as f:
        json.dump(metadata, f, indent=2)
    
    print(f"Model saved to {model_path}")

def train_crop_price_model():
    """Main function to train the crop price prediction model"""
    print("Starting model training...")
    
    try:
        # Load data
        df = load_historical_data()
        if df is None or df.empty:
            print("No historical data found. Please upload data first.")
            return False
        
        print(f"Loaded {len(df)} records")
        
        # Preprocess data
        X, y, le_region, le_crop = preprocess_data(df)
        
        if X.empty:
            print("No valid data for training")
            return False
        
        # Train models
        model, model_name = train_models(X, y)
        
        if model is None:
            print("Failed to train any model")
            return False
        
        # Save model
        save_model(model, model_name)
        
        print("Model training completed successfully!")
        return True
        
    except Exception as e:
        print(f"Error during model training: {str(e)}")
        return False

def create_sample_data():
    """Create sample data for testing if no data exists"""
    print("Creating sample data...")
    
    # Sample data for Tanzanian crops
    regions = ['Arusha', 'Dodoma', 'Mbeya', 'Mwanza', 'Dar es Salaam']
    crops = ['maize', 'rice', 'beans', 'sunflower', 'wheat']
    
    data = []
    base_date = datetime(2020, 1, 1)
    
    for i in range(1000):  # Create 1000 sample records
        date = base_date + pd.Timedelta(days=np.random.randint(0, 1460))  # 4 years
        region = np.random.choice(regions)
        crop = np.random.choice(crops)
        
        # Base prices for different crops (in TZS per 100kg)
        base_prices = {
            'maize': 80000, 'rice': 120000, 'beans': 150000,
            'sunflower': 200000, 'wheat': 100000
        }
        
        # Add seasonal variation
        month = date.month
        seasonal_factor = 1 + 0.3 * np.sin(2 * np.pi * month / 12)
        
        # Add regional variation
        regional_factor = 1 + np.random.normal(0, 0.2)
        
        price = base_prices[crop] * seasonal_factor * regional_factor
        
        data.append({
            'date': date.strftime('%Y-%m-%d'),
            'region': region,
            'crop': crop,
            'price': round(price, 2)
        })
    
    # Save to database
    conn = sqlite3.connect('crop_predictions.db')
    cursor = conn.cursor()
    
    for record in data:
        cursor.execute('''
            INSERT INTO historical_data (date, region, crop, price)
            VALUES (?, ?, ?, ?)
        ''', (record['date'], record['region'], record['crop'], record['price']))
    
    conn.commit()
    conn.close()
    
    print(f"Created {len(data)} sample records")
    return True

if __name__ == '__main__':
    # Check if we have data, if not create sample data
    conn = sqlite3.connect('crop_predictions.db')
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM historical_data')
    count = cursor.fetchone()[0]
    conn.close()
    
    if count == 0:
        print("No historical data found. Creating sample data...")
        create_sample_data()
    
    # Train the model
    success = train_crop_price_model()
    
    if success:
        print("Model training completed successfully!")
    else:
        print("Model training failed!")
