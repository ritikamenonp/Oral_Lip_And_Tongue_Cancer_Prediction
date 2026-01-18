# 🦷 Orallip - Oral Cancer Detection System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.20.0-orange.svg)
![Flask](https://img.shields.io/badge/Flask-3.1.2-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**A Deep Learning-powered Web Application for Early Detection of Oral Cancer**

[Features](#features) • [Demo](#demo) • [Installation](#installation) • [Usage](#usage) • [Model](#model) • [Contributing](#contributing)

</div>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Model Architecture](#model-architecture)
- [Dataset](#dataset)
- [API Endpoints](#api-endpoints)
- [Screenshots](#screenshots)
- [Performance](#performance)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

---

## 🔍 Overview

**Orallip** is an AI-powered web application designed to assist in the early detection of oral cancer through image analysis. Using deep learning and convolutional neural networks (CNN), the system analyzes uploaded oral cavity images and provides instant predictions to classify them as **Cancer** or **Non-Cancer**.

Early detection of oral cancer significantly improves treatment outcomes and survival rates. This project aims to provide an accessible, fast, and accurate preliminary screening tool for healthcare professionals and individuals.

### 🎯 Key Objectives

- Provide a user-friendly interface for oral cancer detection
- Achieve high accuracy in classifying oral cavity images
- Enable quick preliminary screening before clinical diagnosis
- Support healthcare professionals with AI-assisted diagnosis

---

## ✨ Features

- 🧠 **Deep Learning Model**: Trained CNN model for accurate oral cancer detection
- 🖼️ **Image Upload**: Support for common image formats (JPG, PNG, JPEG)
- ⚡ **Real-time Predictions**: Instant classification results
- 🎨 **Modern UI**: Clean, responsive web interface built with Bootstrap
- 🔒 **Secure File Handling**: Safe image upload and processing
- 📊 **High Accuracy**: Trained on a comprehensive dataset of oral cavity images
- 🌐 **Cross-platform**: Works on any device with a web browser
- 🔄 **CORS Enabled**: Ready for frontend integration

---

## 🛠️ Technology Stack

### Backend
- **Python 3.12** - Core programming language
- **Flask 3.1.2** - Web framework
- **TensorFlow 2.20.0** - Deep learning framework
- **Keras** - High-level neural networks API

### Frontend
- **HTML5/CSS3** - Structure and styling
- **JavaScript** - Interactive functionality
- **Bootstrap 5** - Responsive design framework
- **AOS** - Animate On Scroll library
- **GLightbox** - Lightbox plugin
- **Swiper** - Touch slider

### ML/AI Libraries
- **NumPy 1.26.4** - Numerical computing
- **Pillow** - Image processing
- **h5py** - Model storage format

### Other Tools
- **Flask-CORS** - Cross-Origin Resource Sharing
- **Werkzeug** - WSGI utility library

---

## 📁 Project Structure

```
Orallip-v2/
│
├── app.py                          # Main Flask application
├── predict.py                      # Prediction logic and model inference
├── train.py                        # Model training script
├── oral_cancer_model.h5           # Pre-trained CNN model (H5 format)
├── README.md                       # Project documentation
│
├── DATASET/                        # Training and testing data
│   ├── train/
│   │   ├── cancer/                # Training images - cancer cases
│   │   └── non-cancer/            # Training images - non-cancer cases
│   ├── val/
│   │   ├── cancer/                # Validation images - cancer cases
│   │   └── non-cancer/            # Validation images - non-cancer cases
│   └── test/
│       ├── cancer/                # Test images - cancer cases
│       └── non-cancer/            # Test images - non-cancer cases
│
├── Encode_Decode_utils/           # Utility functions
│   └── utils.py                   # Base64 encoding/decoding utilities
│
├── static/                        # Static web assets
│   ├── index12.html              # Prediction interface
│   └── assets/
│       ├── css/
│       │   └── style.css         # Custom styles
│       ├── img/                  # Image assets
│       ├── js/
│       │   └── main.js           # JavaScript functionality
│       └── vendor/               # Third-party libraries
│           ├── bootstrap/
│           ├── aos/
│           ├── glightbox/
│           ├── swiper/
│           └── boxicons/
│
├── templates/                     # Flask HTML templates
│   └── index.html                # Homepage template
│
├── uploads/                       # Temporary storage for uploaded images
│
└── venv/                         # Python virtual environment
```

---

## 🚀 Installation

### Prerequisites

- **Python 3.12** or higher
- **pip** (Python package manager)
- **Git** (optional, for cloning)
- 4GB+ RAM recommended
- Modern web browser

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/orallip-v2.git
cd orallip-v2
```

*Or download and extract the ZIP file.*

### Step 2: Create Virtual Environment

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

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install flask flask-cors tensorflow numpy pillow werkzeug
```

**Or install from requirements file:**
```bash
pip install -r requirements.txt
```

### Step 4: Download Required Files

**Model File (Required)**

The trained model file (`oral_cancer_model.h5` - 399 MB) is not included in the repository due to GitHub's file size limitations.

**Download the model:**
1. Download `oral_cancer_model.h5` from: **[Add your Google Drive/Dropbox link]**
2. Place it in the project root directory: `Orallip-v2/oral_cancer_model.h5`

**Dataset (Optional - for training only)**

If you want to retrain the model, download the dataset:
1. Download the dataset from: **[Add your dataset link]**
2. Extract to the `DATASET/` folder
3. Ensure the structure matches:
   ```
   DATASET/
   ├── train/
   │   ├── cancer/
   │   └── non-cancer/
   ├── val/
   │   ├── cancer/
   │   └── non-cancer/
   └── test/
       ├── cancer/
       └── non-cancer/
   ```

### Step 5: Verify Installation

```bash
python -c "import flask, flask_cors, tensorflow, numpy, PIL; print('✓ All dependencies installed successfully!')"
```

---

## 💻 Usage

### Prerequisites Before Running

⚠️ **Important:** Make sure you have downloaded the model file (`oral_cancer_model.h5`) and placed it in the project root directory. The app will not work without it!

### Running the Application

1. **Activate the virtual environment** (if not already activated):
   ```powershell
   # Windows
   .\venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

2. **Start the Flask server**:
   ```bash
   python app.py
   ```

3. **Access the application**:
   - Open your browser and navigate to: **http://127.0.0.1:5000**
   - Or use: **http://localhost:5000**

4. **Using the interface**:
   - Click on **"Get Started"** on the homepage
   - Upload an oral cavity image (JPG, PNG, or JPEG)
   - Click **"Predict!"** button
   - View the prediction result: **Oral Cancer** or **Non Cancer**

### Stopping the Server

Press `Ctrl + C` in the terminal to stop the Flask development server.

---

## 🧠 Model Architecture

### Overview

The oral cancer detection model is built using **Convolutional Neural Networks (CNN)** implemented with TensorFlow/Keras.

### Model Specifications

- **Input Size**: 256x256x3 (RGB images)
- **Architecture**: Custom CNN with multiple convolutional and pooling layers
- **Output**: Binary classification (Cancer / Non-Cancer)
- **Activation**: Softmax for final classification
- **Optimizer**: Adam optimizer
- **Loss Function**: Categorical crossentropy

### Training Configuration

```python
IMAGE_SIZE = 256
BATCH_SIZE = 32
CHANNELS = 3
EPOCHS = 50
```

### Data Augmentation

The model uses extensive data augmentation during training:
- **Rescaling**: Normalization (1./255)
- **Horizontal Flip**: Random horizontal flipping
- **Zoom Range**: 0.3 (30% zoom variation)
- **Shear Range**: 0.2 (20% shear transformation)

### Preprocessing Pipeline

1. Image resizing to 256x256 pixels
2. Conversion to numpy array
3. Normalization (pixel values 0-1)
4. Batch dimension expansion
5. Model prediction
6. Argmax classification

---Overview

⚠️ **Note:** The dataset is **not included** in this repository due to size constraints and privacy considerations.

### Dataset Structure

The dataset should be organized into three main splits:

- **Training Set** (`DATASET/train/`): Used for model training
- **Validation Set** (`DATASET/val/`): Used for hyperparameter tuning
- **Test Set** (`DATASET/test/`): Used for final evaluation

Each split contains two classes:
- `cancer/` - Images showing oral cancer lesions
- `non-cancer/` - Normal oral cavity images

### Data Format

- **Image Format**: JPG, PNG
- **Input Size**: 256x256 pixels
- **Color Space**: RGB (3 channels)
- **Classes**: 2 (Binary classification)

### Downloading the Dataset

**For Training/Research:**

If you need to retrain or modify the model:

1. Download the dataset from: **[Add your dataset hosting link - Google Drive, Kaggle, etc.]**
2. Extract the downloaded archive
3. Place the folders in the `DATASET/` directory
4. Verify the structure matches:
   ```
   DATASET/
   ├── train/
   │   ├── cancer/
   │   └── non-cancer/
   ├── val/
   │   ├── cancer/
   │   └── non-cancer/
   └── test/
       ├── cancer/
       └── non-cancer/
   ```

**For Inference Only:**

If you only want to use the pre-trained model for predictions, you **don't need** to download the dataset. Just download the model file as described in the [Installation](#installation) section.

### Dataset Statistics

*(Add your actual statistics here)*

- Total Images: XXX
- Training Images: XXX (Cancer: XXX, Non-Cancer: XXX)
- Validation Images: XXX (Cancer: XXX, Non-Cancer: XXX)
- Test Images: XXX (Cancer: XXX, Non-Cancer: XXX)
1. Organize images into the folder structure shown above
2. Ensure balanced class distribution when possible
3. Use high-quality, clear images of oral cavities
4. Remove duplicates and low-quality images

---

## 🔌 API Endpoints

### 1. Homepage

**GET** `/`

Returns the main landing page.

**Response**: HTML template

---

### 2. Prediction Endpoint

**POST** `/predict`

Accepts an image file and returns the classification result.

**Request:**
```http
POST /predict HTTP/1.1
Content-Type: multipart/form-data

file: [image file]
```

**Response:**
```json
"Oral Cancer"
```
or
```json
"Non Cancer"
```

**cURL Example:**
```bash
curl -X POST -F "file=@path/to/image.jpg" http://127.0.0.1:5000/predict
```

**Python Example:**
```python
import requests

url = "http://127.0.0.1:5000/predict"
files = {"file": open("oral_image.jpg", "rb")}
response = requests.post(url, files=files)
print(response.text)
```

**JavaScript Example:**
```javascript
const formData = new FormData();
formData.append('file', fileInput.files[0]);

fetch('http://127.0.0.1:5000/predict', {
    method: 'POST',
    body: formData
})
.then(response => response.text())
.then(data => console.log(data));
```

---

## 📸 Screenshots

### Homepage
*Landing page with project introduction and call-to-action*

### Prediction Interface
*Upload and analyze oral cavity images*

### Results Display
*Instant classification results with confidence*

---

## 📈 Performance

### Model Metrics

*(Add your actual metrics after training)*

- **Training Accuracy**: XX%
- **Validation Accuracy**: XX%
- **Test Accuracy**: XX%
- **Precision**: XX%
- **Recall**: XX%
- **F1-Score**: XX%

### Inference Speed

- **Average Prediction Time**: ~2-3 seconds
- **Model Size**: ~XX MB
- **Memory Usage**: ~XXX MB

---

## 🔮 Future Enhancements

- [ ] **Multi-class Classification**: Detect different types of oral lesions
- [ ] **Confidence Scores**: Display prediction confidence percentages
- [ ] **Image Preprocessing**: Auto-enhance and crop regions of interest
- [ ] **Patient History**: Track multiple scans over time
- [ ] **Report Generation**: Generate PDF reports with findings
- [ ] **Mobile Application**: Native iOS and Android apps
- [ ] **Cloud Deployment**: Deploy on AWS/Azure/GCP
- [ ] **Real-time Camera**: Direct camera capture and analysis
- [ ] **Multi-language Support**: Internationalization (i18n)
- [ ] **Doctor Dashboard**: Professional interface for clinicians
- [ ] **Model Explainability**: Grad-CAM visualization of decision areas
- [ ] **Batch Processing**: Analyze multiple images simultaneously

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Commit your changes**
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/AmazingFeature
   ```
5. **Open a Pull Request**

### Contribution Guidelines

- Follow PEP 8 style guide for Python code
- Write clear commit messages
- Add tests for new features
- Update documentation as needed
- Ensure all tests pass before submitting

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2026 Orallip Team

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

## ⚠️ Disclaimer

**IMPORTANT**: This application is designed for **educational and research purposes only**. It is **NOT** a substitute for professional medical advice, diagnosis, or treatment.

- Always consult qualified healthcare professionals for medical concerns
- Do not rely solely on AI predictions for diagnosis
- This tool should be used as a preliminary screening aid only
- Results should be verified by licensed medical practitioners
- The developers are not liable for any medical decisions based on this tool

---

## 👥 Authors & Contributors

**Lead Developer**: [Your Name]
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

---

## 🙏 Acknowledgments

- Dataset providers and medical institutions
- TensorFlow and Keras development teams
- Flask framework contributors
- Bootstrap and frontend library developers
- Healthcare professionals who provided domain expertise
- Open-source community

---

## 📞 Contact

For questions, suggestions, or collaborations:

- **Email**: your.email@example.com
- **GitHub Issues**: [Create an issue](https://github.com/yourusername/orallip-v2/issues)
- **LinkedIn**: [Your LinkedIn Profile](https://linkedin.com/in/yourprofile)

---

## 📚 References

1. *World Health Organization (WHO)* - Oral Cancer Statistics
2. *American Cancer Society* - Oral Cavity and Oropharyngeal Cancer
3. *Deep Learning for Medical Image Analysis* - Various research papers
4. *TensorFlow Documentation* - https://www.tensorflow.org/
5. *Flask Documentation* - https://flask.palletsprojects.com/

---

## 🌟 Star History

If you find this project helpful, please consider giving it a ⭐ on GitHub!

---

<div align="center">

**Made with ❤️ for better healthcare**

[⬆ Back to Top](#-orallip---oral-cancer-detection-system)

</div>
