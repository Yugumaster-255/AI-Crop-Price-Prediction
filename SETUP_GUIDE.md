# 🚀 Quick Setup Guide - AI Crop Price Prediction System

## Prerequisites
- Python 3.8 or higher
- Internet connection for downloading packages

## 🎯 Quick Start (3 Steps)

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
**Option A: Using the startup script (Recommended)**
```bash
python run.py
```

**Option B: Direct Flask run**
```bash
python app.py
```

**Option C: Windows Batch file**
```bash
start.bat
```

### Step 3: Access the Application
- Open your web browser
- Go to: `http://localhost:5000`
- Start using the system!

## 📋 First-Time Setup

### 1. Upload Sample Data
1. Go to "Pakia Data" (Upload Data)
2. Click "Pakia Data ya Mfano" (Download Sample Data)
3. Upload the downloaded CSV file

### 2. Train the Model
1. Click "Fundisha Model" (Train Model) button
2. Wait for training to complete
3. You'll see a success message

### 3. Make Your First Prediction
1. Go to "Tabiri Bei" (Predict Price)
2. Select: Maize, Arusha, December
3. Click "Tabiri Bei"
4. View your prediction!

## 🔧 Troubleshooting

### Python Not Found
- Install Python from: https://python.org
- Make sure to check "Add Python to PATH" during installation

### Package Installation Failed
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Port Already in Use
- Change port in `app.py`: `app.run(port=5001)`
- Or kill the process using port 5000

### Database Errors
- Delete `crop_predictions.db` file
- Restart the application

## 📱 Mobile Testing
- The system is mobile-friendly
- Test on your phone: `http://[your-ip]:5000`
- Find your IP: `ipconfig` (Windows) or `ifconfig` (Mac/Linux)

## 🌐 Network Access
To access from other devices on your network:
1. Find your computer's IP address
2. Use: `http://[your-ip]:5000`
3. Make sure firewall allows port 5000

## 📊 Sample Data Included
The system comes with sample data for:
- 8 Tanzanian regions
- 8 crop types
- 12 months of data
- Ready to use immediately

## 🎉 Success Indicators
You'll know it's working when you see:
- ✅ Green success messages
- 📊 Charts and visualizations
- 🤖 AI predictions working
- 📱 Mobile-friendly interface

## 🆘 Need Help?
1. Check the main README.md file
2. Review error messages (they're in Kiswahili and English)
3. Ensure all files are in the correct directories
4. Try the troubleshooting steps above

---
**Karibu kwenye Mfumo wa Kutabiri Bei za Mazao!**
*Welcome to the AI Crop Price Prediction System!*
