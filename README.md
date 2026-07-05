## 📌 Project Structure Explanation

| Folder / File | Purpose |
|-------------------------------|-----------------------------------------------------------|
| `dataset/` | Contains the training dataset with **Cat** and **Dog** image folders |
| `dataset/Cat/` | Images belonging to the Cat class |
| `dataset/Dog/` | Images belonging to the Dog class |
| `model/` | Stores the notebook, trained models, and labels |
| `model/train_model.ipynb` | Jupyter Notebook used for data preprocessing, CNN training, evaluation, and model saving |
| `model/saved_model/` | Directory containing the trained TensorFlow/Keras model |
| `model/saved_model/final_model.keras` | Final trained CNN model used by the Flask application for prediction |
| `model/labels.txt` | Stores the class labels (Cat, Dog) used during inference |
| `static/` | Contains static assets used by the Flask web application |
| `static/style.css` | CSS file for styling the web interface |
| `static/images/` | Stores icons, logos, and UI images |
| `static/uploads/` | Temporarily stores images uploaded by users for prediction |
| `templates/` | HTML templates rendered by Flask |
| `templates/index.html` | Home page containing the image upload form |
| `templates/result.html` | Displays the uploaded image, predicted class, and confidence score |
| `app.py` | Main Flask application that handles routing, file uploads, and prediction requests |
| `utils.py` | Loads the trained model, preprocesses images, and performs predictions |
| `README.md` | Project documentation and usage instructions |
| `.gitignore` | Excludes unnecessary files such as dataset, cache, and uploaded images from Git tracking |
