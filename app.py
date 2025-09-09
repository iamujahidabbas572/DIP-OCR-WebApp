from flask import Flask, render_template, request
import os
from keras.models import load_model
import numpy as np
import matplotlib.pyplot as plt
from keras.preprocessing.image import load_img, img_to_array
import pickle
import uuid

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

# Load trained model and label encoder
model = load_model("model.h5")
with open("label_encoder.pkl", "rb") as f:
    le = pickle.load(f)

IMG_SIZE = 28

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    plot_path = None

    if request.method == "POST":
        file = request.files["image"]
        if file:
            filename = f"{uuid.uuid4()}.png"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)

            # Preprocess image
            img = load_img(file_path, color_mode='grayscale', target_size=(IMG_SIZE, IMG_SIZE))
            img = img_to_array(img) / 255.0
            img = img.reshape(1, IMG_SIZE, IMG_SIZE, 1)

            # Predict
            pred = model.predict(img)
            pred_class = np.argmax(pred)
            predicted_label = le.inverse_transform([pred_class])[0]
            prediction = f"Recognized Character/Digit: {predicted_label}"

            # Plot
            plt.imshow(img.reshape(IMG_SIZE, IMG_SIZE), cmap='gray')
            plt.title(prediction)
            plt.axis('off')
            plot_path = os.path.join("static", f"plot_{uuid.uuid4()}.png")
            for path in [plot_path, 'static/prediction_plot.png']:
              plt.savefig(path, bbox_inches='tight')

            plt.close()

    return render_template("index.html", prediction=prediction, plot_path=plot_path)
if __name__ == "__main__":
    app.run(debug=True)

# STEPS TO RUN
# type python app.py on vscode terminal then paste the following link on chrome and RUN 
# http://127.0.0.1:5000/
# *** BOOM *** ENJOY OCR ***