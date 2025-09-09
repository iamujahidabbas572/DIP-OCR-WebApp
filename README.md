# Alphanumeric Character Recognition (OCR)

This project is an Optical Character Recognition (OCR) system built using a Deep Learning model (Keras/TensorFlow) and a Flask web application. It is capable of recognizing handwritten digits, uppercase characters, and special symbols from uploaded images.

## Features
- **Deep Learning Model**: Trained to classify grayscale images of characters and digits.
- **Flask Web App**: Provides an intuitive user interface for uploading an image and viewing the recognized character along with its plotted image.
- **Dataset Support**: Supports a wide range of characters including digits (`0-9`), alphabets (`A-Z`), and special characters (`#`, `$`, `&`, `@`).

## Project Structure
- `app.py`: The main Flask web application script.
- `model.h5`: The pre-trained Keras Deep Learning model.
- `label_encoder.pkl`: Label encoder used to decode model predictions into readable characters.
- `project.ipynb`: Jupyter notebook containing data exploration, model training, and evaluation.
- `dataset/`: Directory containing the training data organized in subfolders for each class.
- `templates/` & `static/`: HTML templates and static files (like dynamically generated prediction plots) for the web interface.
- `uploads/`: Directory to temporarily store images uploaded by the user.
- `i221969_MujahidAbbas_DIP_PROJECT.docx` & `Digit_Recognition_Presentation[1].pptx`: Project report and presentation.

## Requirements
To run this project, make sure you have Python installed and set up a virtual environment (`venv`). The required libraries include:
- `Flask`
- `Keras` / `TensorFlow`
- `numpy`
- `matplotlib`
- `scikit-learn`
- `Pillow`

## How to Run
1. Open your terminal or command prompt in the project directory.
2. Activate the virtual environment (if you are using the included `venv`):
   - On Windows: `venv\Scripts\activate`
   - On Mac/Linux: `source venv/bin/activate`
3. Run the Flask application:
   ```bash
   python app.py
   ```
4. Open your web browser and navigate to: [http://127.0.0.1:5000/](http://127.0.0.1:5000/)
5. Upload an image of a character/digit and enjoy the OCR prediction!

## Author
Mujahid Abbas (i221969)
Digital Image Processing (DIP) Project
