# Detection of Neovascularization in Fundus Images Using Transfer Learning

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-Image%20Processing-green.svg)
![License](https://img.shields.io/badge/License-Academic-lightgrey.svg)

## 📖 Introduction

Diabetic Retinopathy (DR) is one of the leading causes of blindness among diabetic patients worldwide. During the advanced stage, known as **Proliferative Diabetic Retinopathy (PDR)**, abnormal blood vessels begin to grow on the retina. This condition is called **Neovascularization (NV)** and requires immediate medical attention.

This project proposes an automated deep learning-based system for detecting neovascularization in retinal fundus images using **Transfer Learning**. The system assists ophthalmologists by providing fast and reliable predictions, enabling early diagnosis and timely treatment.

---

## 🎯 Project Objectives

* Develop an automated system to detect neovascularization from retinal fundus images.
* Improve diagnostic accuracy using Transfer Learning.
* Reduce manual screening time for ophthalmologists.
* Assist in the early diagnosis of Proliferative Diabetic Retinopathy.

---

## 🚀 Key Features

* Automated retinal image analysis
* Deep learning-based image classification
* Transfer Learning using pre-trained CNN models
* Image preprocessing and augmentation
* High-accuracy retinal disease prediction
* Performance evaluation using multiple metrics
* Easy-to-use prediction pipeline

---

## 🏗️ System Architecture

```
Fundus Image
      │
      ▼
Image Preprocessing
      │
      ▼
Data Augmentation
      │
      ▼
Transfer Learning Model
      │
      ▼
Feature Extraction
      │
      ▼
Classification
      │
      ▼
Prediction
```

---

## 🧠 Methodology

The project follows the workflow below:

1. Collection of retinal fundus image dataset.
2. Image preprocessing and resizing.
3. Data augmentation to improve model generalization.
4. Selection of a pre-trained Convolutional Neural Network.
5. Fine-tuning the model using transfer learning.
6. Model training and validation.
7. Performance evaluation.
8. Prediction on unseen retinal images.

---

## 🛠️ Technology Stack

| Category                | Technology                 |
| ----------------------- | -------------------------- |
| Programming Language    | Python                     |
| Deep Learning           | TensorFlow / Keras         |
| Computer Vision         | OpenCV                     |
| Data Processing         | NumPy, Pandas              |
| Visualization           | Matplotlib                 |
| Machine Learning        | Scikit-learn               |
| Development Environment | Jupyter Notebook / VS Code |
| Version Control         | Git & GitHub               |

---

## 📂 Project Structure

```
Detection-of-Neovascularization/
│
├── dataset/
│   ├── train/
│   ├── validation/
│   └── test/
│
├── models/
│
├── notebooks/
│
├── images/
│
├── train.py
├── predict.py
├── preprocessing.py
├── requirements.txt
├── README.md
└── results/
```

---

## 📊 Dataset

The project uses retinal fundus images for detecting neovascularization associated with diabetic retinopathy.

> **Note:** The dataset is not included in this repository because of its large size and licensing restrictions. Public retinal datasets or institution-approved datasets may be used for training and evaluation.

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/Somitri/fundus-neovascularization-detection.git
```

### Navigate to the Project Directory

```bash
cd fundus-neovascularization-detection
```

### Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Train the Model

```bash
python train.py
```

### Predict Using a Trained Model

```bash
python predict.py
```

---

## 📈 Performance Metrics

The trained model is evaluated using the following metrics:

* Accuracy
* Precision
* Recall
* F1-Score
* Confusion Matrix
* ROC Curve
* AUC Score

---

## 🔬 Applications

* Early detection of diabetic retinopathy
* Clinical decision support systems
* Ophthalmology screening programs
* Medical image analysis
* AI-assisted healthcare

---

## 🔮 Future Enhancements

* Multi-class diabetic retinopathy classification
* Explainable AI (Grad-CAM visualization)
* Web application deployment
* Mobile application integration
* Cloud-based diagnosis system
* Real-time retinal image analysis

---

## 📸 Results

The following outputs can be added to this repository:

* Sample retinal fundus images
* Training accuracy graph
* Validation accuracy graph
* Training loss graph
* Confusion matrix
* ROC curve
* Prediction screenshots

---

## 📚 References

This project is based on research in diabetic retinopathy detection, retinal image analysis, and transfer learning techniques for medical image classification. For detailed literature references, refer to the accompanying project documentation.

---

## 👩‍💻 Author

**Somitri A**

B.Tech Project

GitHub: https://github.com/Somitri

---

## 📄 License

This project is developed for academic and educational purposes only.

If you use this work for research or learning, please provide appropriate attribution.
