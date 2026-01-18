import numpy as np
import os
from tensorflow import keras
from tensorflow.keras.models import load_model
from werkzeug.utils import secure_filename
from tensorflow.keras.preprocessing import image
from flask import render_template
import io

class OralCancerDetector:
 
    def predictOralCancerImage(self, image_file):

        self.image_file = image_file

        # Load the oral cancer detection model
        model = load_model('oral_cancer_model.h5')

        # Save the file to ./uploads
        basepath = os.path.dirname(__file__)

        file_path = os.path.join(basepath, 'uploads', secure_filename(self.image_file.filename))

        # Save the uploaded image
        self.image_file.save(file_path)

        # Preprocess the image for model input
        test_image = image.load_img(file_path, target_size=(256, 256))
        test_image = image.img_to_array(test_image)
        test_image = test_image / 255
        test_image = np.expand_dims(test_image, axis=0)

        # Perform prediction
        preds = model.predict(test_image)
        preds = np.argmax(preds, axis=1)

        # Determine the prediction result
        if preds == 0:
            prediction = "Oral Cancer"
            return prediction
        else:
            prediction = "Non Cancer"
            return prediction
