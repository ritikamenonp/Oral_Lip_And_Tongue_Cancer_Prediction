# 📦 Model & Dataset Download Guide

This document provides instructions for downloading the required files to run the Orallip project.

## 🎯 What You Need

### For Running the Application (Prediction Only)
- ✅ **Model File**: `oral_cancer_model.h5` (399 MB) - **REQUIRED**
- ❌ Dataset: Not needed for predictions

### For Training/Development
- ✅ **Model File**: `oral_cancer_model.h5` (399 MB) - Optional (if retraining)
- ✅ **Dataset**: Complete training, validation, and test sets - **REQUIRED**

---

## 📥 Download Links

### Model File

**File**: `oral_cancer_model.h5`  
**Size**: 399 MB  
**Format**: Keras H5 format

**Download from:**
- 🔗 **Google Drive**: [Add your link here]
- 🔗 **Dropbox**: [Add your link here]
- 🔗 **OneDrive**: [Add your link here]

**Installation:**
1. Download the file
2. Place it in the project root: `Orallip-v2/oral_cancer_model.h5`
3. Verify the file is in the correct location:
   ```
   Orallip-v2/
   ├── app.py
   ├── oral_cancer_model.h5  ← Should be here
   ├── predict.py
   └── ...
   ```

---

### Dataset (Optional)

**Total Size**: ~XXX GB  
**Format**: JPG/PNG images

**Download from:**
- 🔗 **Kaggle**: [Add your link here]
- 🔗 **Google Drive**: [Add your link here]
- 🔗 **Academic Repository**: [Add your link here]

**Installation:**
1. Download the dataset archive
2. Extract the contents
3. Move/Copy to the `DATASET/` folder in your project
4. Verify the structure:
   ```
   DATASET/
   ├── train/
   │   ├── cancer/
   │   │   ├── image1.jpg
   │   │   ├── image2.jpg
   │   │   └── ...
   │   └── non-cancer/
   │       ├── image1.jpg
   │       ├── image2.jpg
   │       └── ...
   ├── val/
   │   ├── cancer/
   │   └── non-cancer/
   └── test/
       ├── cancer/
       └── non-cancer/
   ```

---

## ✅ Verification

### Verify Model File

**Windows PowerShell:**
```powershell
Test-Path .\oral_cancer_model.h5
# Should output: True
```

**Linux/macOS:**
```bash
ls -lh oral_cancer_model.h5
# Should show: -rw-r--r--  1 user  staff   399M  oral_cancer_model.h5
```

**Python:**
```python
import os
from tensorflow.keras.models import load_model

# Check if file exists
if os.path.exists('oral_cancer_model.h5'):
    print("✓ Model file found!")
    
    # Try to load it
    try:
        model = load_model('oral_cancer_model.h5')
        print(f"✓ Model loaded successfully!")
        print(f"  Input shape: {model.input_shape}")
        print(f"  Output shape: {model.output_shape}")
    except Exception as e:
        print(f"✗ Error loading model: {e}")
else:
    print("✗ Model file not found!")
    print("  Please download oral_cancer_model.h5 and place it in the project root.")
```

### Verify Dataset (Optional)

```python
import os

dataset_path = 'DATASET'
required_dirs = [
    'train/cancer',
    'train/non-cancer',
    'val/cancer',
    'val/non-cancer',
    'test/cancer',
    'test/non-cancer'
]

print("Dataset Structure Check:")
for dir_path in required_dirs:
    full_path = os.path.join(dataset_path, dir_path)
    exists = os.path.exists(full_path)
    status = "✓" if exists else "✗"
    
    if exists:
        count = len(os.listdir(full_path))
        print(f"{status} {dir_path}: {count} images")
    else:
        print(f"{status} {dir_path}: NOT FOUND")
```

---

## 🚨 Troubleshooting

### Model File Issues

**Problem**: "Model file not found" error
- **Solution**: Ensure `oral_cancer_model.h5` is in the project root directory (same level as `app.py`)

**Problem**: "Unable to load model" error
- **Solution**: File might be corrupted. Re-download and verify file size (should be ~399 MB)

**Problem**: Model loads but predictions fail
- **Solution**: Check TensorFlow version compatibility. This model was trained with TensorFlow 2.20.0

### Dataset Issues

**Problem**: "Directory not found" error when training
- **Solution**: Verify dataset structure matches exactly as shown above

**Problem**: "No images found" error
- **Solution**: Ensure images are directly in the `cancer/` and `non-cancer/` folders, not in subfolders

---

## 📝 File Checksums

To verify file integrity after download:

### Model File
- **Filename**: `oral_cancer_model.h5`
- **Size**: 399 MB (418,545,664 bytes)
- **MD5**: [Add your MD5 hash here]
- **SHA256**: [Add your SHA256 hash here]

**Generate checksums:**

**Windows PowerShell:**
```powershell
Get-FileHash .\oral_cancer_model.h5 -Algorithm MD5
Get-FileHash .\oral_cancer_model.h5 -Algorithm SHA256
```

**Linux/macOS:**
```bash
md5sum oral_cancer_model.h5
sha256sum oral_cancer_model.h5
```

---

## 💾 Alternative: Using Git LFS

If you want to version control the model file:

1. **Install Git LFS:**
   ```bash
   # Windows (with Git for Windows)
   git lfs install
   
   # macOS
   brew install git-lfs
   git lfs install
   
   # Linux
   sudo apt-get install git-lfs  # Ubuntu/Debian
   git lfs install
   ```

2. **Track the model file:**
   ```bash
   git lfs track "*.h5"
   git add .gitattributes
   git add oral_cancer_model.h5
   git commit -m "Add model file with Git LFS"
   git push
   ```

---

## 📞 Support

If you encounter any issues downloading or setting up the files:

- **Email**: [Your email]
- **GitHub Issues**: [Your GitHub repo issues URL]
- **Documentation**: See main [README.md](README.md) for more information

---

## ⚖️ License & Usage

Please refer to the main project [LICENSE](LICENSE) file for terms of use.

**Note**: If you're downloading a publicly available dataset, ensure you comply with its specific license and citation requirements.
