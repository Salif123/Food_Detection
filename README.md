# Indian Food Classification AI 🍛📱

An end-to-end deep learning project for classifying popular Indian dishes from images using **Transfer Learning (InceptionV3)** and an interactive **Flask Web Application**.

---

## 🌟 Overview

The **Indian Food Classification AI** application automatically recognizes and classifies various traditional Indian dishes. Built with Deep Learning and Computer Vision techniques, the system utilizes pre-trained convolutional neural networks (InceptionV3) fine-tuned on an Indian food image dataset.

### Key Features
- **20 Food Classes Supported**: Burger, Butter Naan, Chai, Chapati, Chole Bhature, Dal Makhani, Dhokla, Fried Rice, Idli, Jalebi, Kaathi Rolls, Kadai Paneer, Kulfi, Masala Dosa, Momos, Paani Puri, Pakode, Pav Bhaji, Pizza, and Samosa.
- **Deep Learning Model**: Uses InceptionV3 with transfer learning, achieving ~92% validation accuracy.
- **Nutritional Breakdown & Health Insights**: Real-time analysis providing Calories, Protein, Carbohydrates, Fats, Dietary Fiber, and health recommendations for each recognized dish.
- **Data Augmentation**: Offline and online image augmentation pipelines to improve generalization and prevent overfitting.
- **Interactive Web Interface**: Clean, responsive Flask application with drag-and-drop image upload, instant predictions, and nutrition breakdown cards.
- **Production Ready**: Gunicorn-compatible web service structure ready for cloud deployment (Heroku, Render, AWS, GCP).

---

## 🏗️ Project Architecture

```
Indian-Food-Classification/
├── app.py                                         # Flask application entry point
├── nutrition.py                                   # Nutritional breakdown & health insights module
├── Procfile                                       # Deployment process file for web host
├── requirements.txt                               # Project Python dependencies
├── model_inceptionV3.h5                           # Trained InceptionV3 Keras model
├── indian-food-classification-using-tensorflow.ipynb # Model training & EDA notebook
├── templates/                                     # HTML UI Templates
│   ├── base.html
│   └── index.html
├── static/                                        # Static assets (CSS, JS, Images)
│   ├── css/main.css
│   ├── js/main.js
│   └── img/
├── dataset/                                       # Training & validation dataset directory
└── uploads/                                       # Temporary image upload storage
```

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.8+
- pip package manager

### 2. Installation
Clone the repository and install the dependencies:

```bash
# Install dependencies
pip install -r requirements.txt
```

### 3. Running the Web Application
Start the Flask development server:

```bash
python app.py
```

Open your browser and navigate to `http://127.0.0.1:5000` to interact with the application.

---

## 📊 Model & Training Details

- **Base Architecture**: InceptionV3 (Pre-trained on ImageNet)
- **Input Dimensions**: 299 x 299 pixels (RGB)
- **Optimizer**: Adam Optimizer
- **Loss Function**: Categorical Cross-Entropy
- **Augmentation Techniques**: Random Rotation, Width/Height Shift, Zoom, Horizontal Flip

Exploratory Data Analysis (EDA) and model development experiments are documented in [`indian-food-classification-using-tensorflow.ipynb`](file:///d:/Antigravity/test/Indian-Food-Classification/indian-food-classification-using-tensorflow.ipynb).

---

## 🙏 Acknowledgements

- Inspired by original work by Sarthak.

---

## 🤝 Contributing & Issues

Contributions, feature requests, and bug reports are welcome! Feel free to open an issue or submit a pull request to enhance the project.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
