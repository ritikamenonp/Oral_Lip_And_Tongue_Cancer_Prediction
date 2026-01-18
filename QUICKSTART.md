# 🚀 Quick Start Guide

Get the Orallip Oral Cancer Detection System running in 5 minutes!

## ⚡ Prerequisites Checklist

Before starting, ensure you have:
- ✅ Python 3.12 installed
- ✅ Internet connection (for downloading dependencies)
- ✅ 2GB free disk space
- ✅ Model file downloaded ([See DOWNLOAD_GUIDE.md](DOWNLOAD_GUIDE.md))

---

## 📋 Step-by-Step Setup

### 1️⃣ Download the Project

**Option A: Clone with Git**
```bash
git clone https://github.com/yourusername/orallip-v2.git
cd orallip-v2
```

**Option B: Download ZIP**
- Download and extract the project ZIP file
- Open terminal/command prompt in the project folder

---

### 2️⃣ Download Model File

**Critical Step - Don't Skip!**

1. Download `oral_cancer_model.h5` (399 MB)
   - Links available in [DOWNLOAD_GUIDE.md](DOWNLOAD_GUIDE.md)
2. Place it in the project root:
   ```
   orallip-v2/
   ├── app.py
   ├── oral_cancer_model.h5  ← Put it here!
   └── ...
   ```

**Quick Check:**
```bash
# Windows
dir oral_cancer_model.h5

# macOS/Linux
ls -lh oral_cancer_model.h5
```

---

### 3️⃣ Create Virtual Environment

**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

---

### 4️⃣ Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

⏱️ This takes ~3-5 minutes (TensorFlow is large)

---

### 5️⃣ Run the Application

```bash
python app.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

---

### 6️⃣ Open in Browser

Open your web browser and go to:
```
http://127.0.0.1:5000
```

🎉 **You're ready!** Click "Get Started" to start detecting oral cancer.

---

## 🖼️ How to Use

1. **Click "Get Started"** on the homepage
2. **Upload an image** of an oral cavity (JPG, PNG, JPEG)
3. **Click "Predict!"**
4. **View results**: Cancer or Non-Cancer classification

---

## ⚠️ Troubleshooting

### Model File Not Found
```
Error: No such file or directory: 'oral_cancer_model.h5'
```
**Solution:** Download the model file and place it in the project root folder.

---

### Import Errors
```
ModuleNotFoundError: No module named 'tensorflow'
```
**Solution:** 
```bash
# Make sure virtual environment is activated
# You should see (venv) in your prompt

# Reinstall dependencies
pip install -r requirements.txt
```

---

### Virtual Environment Activation Issues (Windows PowerShell)
```
cannot be loaded because running scripts is disabled
```
**Solution:**
```powershell
# Run as Administrator
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser

# Or use the activate.bat instead
venv\Scripts\activate.bat
```

---

### Port Already in Use
```
OSError: [Errno 48] Address already in use
```
**Solution:** 
```bash
# Option 1: Stop other Flask apps
# Press Ctrl+C in other terminal windows

# Option 2: Use different port
# Edit app.py, change last line to:
# app.run(debug=True, port=5001)
```

---

### TensorFlow Installation Fails
```
ERROR: Could not install packages due to an OSError
```
**Solution:**
```bash
# Try installing TensorFlow separately
pip install --upgrade pip
pip install tensorflow==2.20.0 --no-cache-dir

# Then install remaining packages
pip install flask flask-cors numpy pillow werkzeug
```

---

## 🔄 Stopping the Application

In the terminal where the app is running:
- Press **`Ctrl + C`**

---

## 🔁 Running Again Later

After initial setup, you only need:

**Windows:**
```powershell
cd orallip-v2
.\venv\Scripts\activate
python app.py
```

**macOS/Linux:**
```bash
cd orallip-v2
source venv/bin/activate
python app.py
```

---

## 📚 Next Steps

- **Read full documentation**: [README.md](README.md)
- **Train your own model**: See [train.py](train.py)
- **Customize the UI**: Edit files in [static/](static/)
- **API integration**: Check [API Endpoints](README.md#api-endpoints) section

---

## 🆘 Need Help?

- **Documentation**: [README.md](README.md)
- **Downloads**: [DOWNLOAD_GUIDE.md](DOWNLOAD_GUIDE.md)
- **GitHub Issues**: [Report a problem](https://github.com/yourusername/orallip-v2/issues)
- **Email**: your.email@example.com

---

## ✅ Success Checklist

- [ ] Python 3.12 installed
- [ ] Project downloaded
- [ ] Model file (`oral_cancer_model.h5`) in root folder
- [ ] Virtual environment created and activated
- [ ] Dependencies installed
- [ ] Flask app running on http://127.0.0.1:5000
- [ ] Can upload and predict images

---

**Happy Cancer Detection! 🦷🔬**
