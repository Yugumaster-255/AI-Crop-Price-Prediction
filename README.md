# AI Crop Price Prediction System (Tanzania Edition)

## Mfumo wa Kutabiri Bei za Mazao - Tanzania

A comprehensive web application that uses Artificial Intelligence (AI) and Machine Learning (ML) to predict future crop prices for Tanzanian farmers. The system helps farmers make informed decisions about which crops to plant, when to sell, and at what price.

## 🎯 Project Overview

This system is designed specifically for Tanzanian farmers, featuring:
- **Bilingual Interface**: Kiswahili-English mix for better accessibility
- **Mobile-Friendly Design**: Optimized for rural users with mobile devices
- **AI-Powered Predictions**: Machine learning models for accurate price forecasting
- **Regional Focus**: Covers major Tanzanian regions and crops

## 🌾 Supported Crops

- **Mahindi (Maize)** - Staple food crop
- **Mpunga (Rice)** - Important cereal crop
- **Maharage (Beans)** - Protein-rich legume
- **Alizeti (Sunflower)** - Oil crop
- **Ngano (Wheat)** - Cereal crop
- **Mtama (Sorghum)** - Drought-resistant grain
- **Uwele (Millet)** - Traditional grain
- **Karanga (Groundnuts)** - Oil and protein crop

## 🗺️ Supported Regions

- Arusha
- Dodoma
- Mbeya
- Mwanza
- Dar es Salaam
- Tanga
- Morogoro
- Iringa

## 🚀 Features

### Core Features
- **Homepage**: Introduction and system overview
- **Data Upload**: CSV file upload for historical price data
- **AI/ML Model**: Automated model training with scikit-learn
- **Price Prediction**: Interactive prediction interface
- **Data Visualization**: Charts and statistics
- **Mobile Responsive**: Works on all devices

### Technical Features
- **Backend**: Flask web framework
- **Database**: SQLite for data storage
- **ML Models**: Random Forest and Linear Regression
- **Frontend**: Bootstrap 5 with custom CSS
- **Charts**: Chart.js for data visualization
- **API**: RESTful API endpoints

## 📋 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or Download the Project**
   ```bash
   # If using git
   git clone <repository-url>
   cd "AI Crop Price Prediction System (Tanzania Edition)"
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   python app.py
   ```

4. **Access the Application**
   - Open your web browser
   - Navigate to `http://localhost:5000`
   - The application will be ready to use!

## 🎮 Usage Guide

### Step 1: Upload Data
1. Go to "Pakia Data" (Upload Data) page
2. Upload a CSV file with columns: Date, Region, Crop, Price
3. Use the provided sample data if you don't have your own

### Step 2: Train the Model
1. Click "Fundisha Model" (Train Model) button
2. Wait for the training to complete
3. The system will automatically select the best model

### Step 3: Make Predictions
1. Go to "Tabiri Bei" (Predict Price) page
2. Select crop type, region, and month
3. Click "Tabiri Bei" to get the prediction
4. View the predicted price and confidence level

### Step 4: View Data
1. Go to "Data" page to see uploaded data
2. View statistics and charts
3. Analyze price trends

## 📊 Data Format

The system expects CSV files with the following format:

```csv
Date,Region,Crop,Price
2023-01-15,Arusha,maize,85000
2023-01-15,Dodoma,rice,120000
2023-01-15,Mbeya,beans,150000
```

### Column Descriptions
- **Date**: Date in YYYY-MM-DD format
- **Region**: Tanzanian region name
- **Crop**: Crop type (maize, rice, beans, etc.)
- **Price**: Price in Tanzanian Shillings (TZS)

## 🔧 API Endpoints

### Prediction API
```
GET /api/predict?crop=maize&region=Arusha&month=December
```

**Response:**
```json
{
  "crop": "maize",
  "region": "Arusha",
  "month": "December",
  "predicted_price": 78000.0,
  "confidence": 85.0
}
```

## 🏗️ Project Structure

```
AI Crop Price Prediction System (Tanzania Edition)/
├── app.py                          # Main Flask application
├── model_training.py               # ML model training
├── requirements.txt                # Python dependencies
├── sample_crop_data.csv            # Sample dataset
├── README.md                      # This file
├── templates/                     # HTML templates
│   ├── base.html                 # Base template
│   ├── home.html                 # Homepage
│   ├── upload.html               # Data upload page
│   ├── predict.html               # Prediction page
│   └── data.html                 # Data visualization page
├── static/                       # Static files
│   ├── style.css                 # Custom CSS
│   └── script.js                 # JavaScript functions
├── models/                       # ML models storage
├── uploads/                      # File upload directory
└── crop_predictions.db          # SQLite database
```

## 🤖 Machine Learning Details

### Models Used
- **Random Forest Regressor**: Primary model for price prediction
- **Linear Regression**: Alternative model for comparison
- **Feature Engineering**: Date, region, and crop encoding

### Training Process
1. Data preprocessing and cleaning
2. Feature extraction and encoding
3. Model training and validation
4. Performance evaluation
5. Model selection and saving

### Performance Metrics
- **R² Score**: Coefficient of determination
- **MSE**: Mean Squared Error
- **Confidence Score**: Model confidence level

## 🌐 Localization

The system supports both English and Kiswahili languages:

### Kiswahili Terms
- **Mazao**: Crops
- **Mkoa**: Region
- **Bei**: Price
- **Tabiri**: Predict
- **Pakia**: Upload
- **Data**: Data

## 🔒 Security Features

- File upload validation
- SQL injection prevention
- Input sanitization
- Error handling

## 🚀 Future Enhancements

### Planned Features
- **Weather Integration**: Weather API integration
- **Voice Assistant**: Kiswahili voice commands
- **Mobile App**: Native mobile application
- **Offline Mode**: Offline functionality
- **Advanced Analytics**: More detailed insights
- **Multi-language Support**: Additional local languages

### Technical Improvements
- **Database Migration**: PostgreSQL support
- **Caching**: Redis for performance
- **API Rate Limiting**: Request throttling
- **Monitoring**: Application monitoring
- **Testing**: Comprehensive test suite

## 🐛 Troubleshooting

### Common Issues

1. **Model Not Trained Error**
   - Solution: Upload data and train the model first

2. **File Upload Issues**
   - Solution: Ensure CSV format with correct columns

3. **Database Errors**
   - Solution: Check file permissions and database file

4. **Port Already in Use**
   - Solution: Change port in app.py or kill existing process

### Error Messages (Kiswahili)
- **"Model haijafundishwa bado"**: Model not trained yet
- **"Hakuna faili lilichaguliwa"**: No file selected
- **"Hitilafu katika kusoma faili"**: Error reading file

## 📞 Support

For technical support or questions:
- Check the troubleshooting section
- Review the error messages
- Ensure all dependencies are installed
- Verify data format requirements

## 📄 License

This project is developed for educational and agricultural purposes in Tanzania. Please use responsibly and consider the local farming context.

## 🤝 Contributing

Contributions are welcome! Please consider:
- Adding new crop types
- Supporting additional regions
- Improving the ML models
- Enhancing the user interface
- Adding new features

## 📈 Performance

- **Training Time**: 1-5 minutes (depending on data size)
- **Prediction Time**: < 1 second
- **Memory Usage**: < 100MB
- **Database Size**: Scales with data

## 🔄 Updates

The system is designed to be easily updated:
- Model retraining with new data
- Feature additions
- Performance improvements
- Bug fixes

---

**Mfumo wa Kutabiri Bei za Mazao - Kusaidia Wakulima wa Tanzania**

*AI Crop Price Prediction System - Helping Tanzanian Farmers*
