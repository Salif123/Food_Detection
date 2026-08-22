import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from flask import Flask, request, render_template, jsonify
from werkzeug.utils import secure_filename
from nutrition import get_nutrition_info

# Create Flask App
app = Flask(__name__)

# Model Configuration
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model_inceptionV3.h5")
model = load_model(MODEL_PATH)

# Class Labels Mapping (raw food name and full string)
FOOD_CLASSES = [
    ("Burger", "This Item is Burger"),
    ("Butter Naan", "This Item is Butter Naan"),
    ("Chai", "This Item is Chai"),
    ("Chapati", "This Item is Chapati"),
    ("Chole Bhature", "This Item is Chole Bhature"),
    ("Dal Makhani", "This Item is Dal Makhani"),
    ("Dhokla", "This Item is Dhokla"),
    ("Fried Rice", "This Item is Fried Rice"),
    ("Idli", "This Item is Idli"),
    ("Jalebi", "This Item is Jalebi"),
    ("Kaathi Rolls", "This Item is Kaathi Rolls"),
    ("Kadai Paneer", "This Item is Kadai Paneer"),
    ("Kulfi", "This Item is Kulfi"),
    ("Masala Dosa", "This Item is Masala Dosa"),
    ("Momos", "This Item is Momos"),
    ("Paani Puri", "This Item is Paani Puri"),
    ("Pakode", "This Item is Pakode"),
    ("Pav Bhaji", "This Item is Pav Bhaji"),
    ("Pizza", "This Item is Pizza"),
    ("Samosa", "This Item is Samosa")
]

def model_predict(img_path, model_obj):
    """Load image, preprocess, and predict class using trained InceptionV3 model."""
    img = image.load_img(img_path, target_size=(299, 299))
    x = image.img_to_array(img)
    x = x / 255.0
    x = np.expand_dims(x, axis=0)

    preds = model_obj.predict(x)
    pred_class_idx = int(np.argmax(preds, axis=1)[0])

    if 0 <= pred_class_idx < len(FOOD_CLASSES):
        return FOOD_CLASSES[pred_class_idx]
    return ("Samosa", "This Item is Samosa")

@app.route('/', methods=['GET'])
def index():
    """Render main application home page."""
    return render_template('index.html')

@app.route('/predict', methods=['GET', 'POST'])
def upload():
    """Handle image file upload and return classification prediction along with nutrition data."""
    if request.method == 'POST':
        f = request.files.get('file')
        if not f or f.filename == '':
            return jsonify({"error": "No image uploaded"}), 400

        basepath = os.path.dirname(__file__)
        uploads_dir = os.path.join(basepath, 'uploads')
        os.makedirs(uploads_dir, exist_ok=True)
        
        file_path = os.path.join(uploads_dir, secure_filename(f.filename))
        f.save(file_path)

        food_name, prediction_text = model_predict(file_path, model)
        nutrition_info = get_nutrition_info(food_name)

        return jsonify({
            "result": prediction_text,
            "food_name": food_name,
            "nutrition": nutrition_info
        })
    return None

if __name__ == '__main__':
    app.run(debug=True)
