
import os
import numpy as np

# Keras
#from tensorflow.keras.applications.resnet50 import preprocess_input
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Flask utils
from flask import Flask, redirect, url_for, request, render_template
from werkzeug.utils import secure_filename
#from gevent.pywsgi import WSGIServer

# Define a flask app
app = Flask(__name__)

# Load your trained model
model = load_model('XCeptionNetwork.h5')
model2 = load_model('XCeptionNetwork2.h5')

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template("login.html")

@app.route('/first', methods=['GET'])
def first():
    return render_template('first.html')

UPLOAD_FOLDER = 'uploads/'
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif', 'tif'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/predict', methods=['GET', 'POST'])
def neovascularization():
    if 'file' not in request.files:
        return render_template('first.html', error='No file selected')

    file = request.files['file']

    if file.filename == '':
        return render_template('first.html', error='No file selected')

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Make prediction
        img_path = file_path
        print(img_path)
        img = image.load_img(img_path, target_size=(224, 224))

        # Preprocessing the image
        x = image.img_to_array(img)
        # x = np.true_divide(x, 255)
        ## Scaling
        x=x/255
        x = np.expand_dims(x, axis=0)

        preds = model.predict(x)
        preds=np.argmax(preds, axis=1)
        print(preds)
        if preds==0:
            preds="Normal"
        elif preds==1:
            preds="Number of Microaneurysms and Hemorrhages Zero"
        elif preds==2:
            preds="No Neovascularization"
        elif preds==3:
            preds="Neovascularization"
        
        result=preds
        return render_template('first.html', prediction=result, image=img_path)

    else:
        return render_template('first.html', error='Invalid file type')

    
@app.route('/second', methods=['GET'])
def second():
    # Main page
    return render_template('second.html')

UPLOAD_FOLDER2 = 'uploads2/'
app.config['UPLOAD_FOLDER2'] = UPLOAD_FOLDER2

@app.route('/detect', methods=['GET', 'POST'])
def Riskofmacularedema():
    if 'file' not in request.files:
        return render_template('second.html', message='No file uploaded')

    file = request.files['file']

    # Check if the file has a valid file extension
    if not allowed_file(file.filename):
        return render_template('second.html', message='Invalid file type')

    # Save the uploaded file to the upload folder
    file_path = os.path.join(app.config['UPLOAD_FOLDER2'], file.filename)
    file.save(file_path)
    # Make prediction
    img_path = file_path
    print(img_path)
    img = image.load_img(img_path, target_size=(224, 224))

    # Preprocessing the image
    x = image.img_to_array(img)
    # x = np.true_divide(x, 255)
    ## Scaling
    x=x/255
    x = np.expand_dims(x, axis=0)

    preds = model2.predict(x)
    preds=np.argmax(preds, axis=1)
    print(preds)
    if preds==0:
        preds="Risk-0"
    elif preds==1:
        preds="Risk-1"
    elif preds==2:
        preds="Risk-2"
    
    results=preds
    return render_template('second.html', message='Upload successful!', predictions=results, images=img_path)


@app.route('/performance')
def performance():
    return render_template("performance.html")

if __name__ == '__main__':
    app.run()
