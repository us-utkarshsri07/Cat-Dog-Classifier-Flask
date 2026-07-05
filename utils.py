import tensorflow as tf
import numpy as np

model = tf.keras.models.load_model("model/saved_model/cat_dog_classifier.keras")

labels = ["Cat", "Dog"]

def predict_image(path):
    img = tf.keras.utils.load_img(path, target_size=(128,128))
    img = tf.keras.utils.img_to_array(img)
    img = img / 255.0
    img = np.expand_dims(img, axis=0)

    pred = model.predict(img, verbose=0)[0][0]

    if pred > 0.5:
        return "Dog", float(pred)
    else:
        return "Cat", float(1-pred)