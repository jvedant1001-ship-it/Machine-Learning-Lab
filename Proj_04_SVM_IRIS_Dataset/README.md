
# 🌸 Iris Flower Classification using Support Vector Machine (SVM)

<p align="center"> <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Machine%20Learning-Supervised-orange" alt="Machine Learning"> <img src="https://img.shields.io/badge/Algorithm-SVM-red" alt="SVM"> <img src="https://img.shields.io/badge/Library-Scikit--learn-F7931E?logo=scikitlearn&logoColor=white" alt="Scikit-learn"> <img src="https://img.shields.io/badge/Status-Completed-success" alt="Status"> </p>

## 📌 Project Overview

This project demonstrates the implementation of a **Support Vector Machine (SVM)** classification algorithm using Python and the Iris dataset.

The objective is to understand how a Linear SVM classifier separates two different classes of Iris flowers based on their sepal measurements.

As part of my Machine Learning learning journey, I implemented this project to explore supervised learning, model training, classification, decision boundary visualization, and model evaluation.

## 🎯 Project Objectives

-   Understand the fundamentals of Support Vector Machine classification.
-   Load and explore the Iris dataset using Scikit-learn.
-   Select relevant features for binary classification.
-   Train an SVM classifier using a Linear Kernel.
-   Visualize the classification results and decision boundary.
-   Evaluate model predictions using a confusion matrix and accuracy score.

## 📊 Dataset Information

The project uses the built-in **Iris dataset** provided by `sklearn.datasets`.

The dataset contains measurements of three Iris flower species:

-   Iris Setosa
-   Iris Versicolor
-   Iris Virginica

For this implementation, only the first 100 samples are selected, corresponding to two classes:

-   Iris Setosa
-   Iris Versicolor

### Selected Features

Feature

Description

Sepal Length

Length of the flower sepal

Sepal Width

Width of the flower sepal

**Dataset configuration:**

-   Total samples used: 100
-   Number of input features: 2
-   Number of target classes: 2

## ⚙️ Algorithm: Support Vector Machine (SVM)

Support Vector Machine is a supervised Machine Learning algorithm commonly used for classification tasks.

It attempts to find an optimal decision boundary, also called a hyperplane, that separates different classes of data.

In this project, a Linear SVM is used to classify the two Iris flower categories based on their sepal measurements.

### Model Configuration

python

```
from sklearn import svm

clf = svm.SVC(kernel='linear', C=1.0)
clf.fit(X, y)

```

Parameter

Value

Purpose

Algorithm

SVC

Support Vector Classification

Kernel

Linear

Creates a linear decision boundary

C

1.0

Controls the regularization strength

Input Features

2

Sepal Length and Sepal Width

## 🛠️ Technologies & Libraries

Technology

Purpose

Python

Programming language

NumPy

Numerical computing and array operations

Matplotlib

Data visualization

Scikit-learn

Dataset loading, SVM classification, and evaluation

## ✨ Implementation & Features

### 1. Dataset Loading

Loaded the Iris dataset using Scikit-learn and selected the first 100 samples with two input features.

### 2. Model Training

Created and trained a Support Vector Classifier using a Linear Kernel.

### 3. Decision Boundary Visualization

Calculated the SVM decision boundary using the trained model's coefficients and intercept.

Used Matplotlib to visualize the two classes and their separating decision boundary.

### 4. Confusion Matrix

Generated a confusion matrix using Scikit-learn to examine the classifier's predictions against the actual class labels.

### 5. Accuracy Evaluation

Calculated the classification accuracy using `accuracy_score()`.

## 📈 Results

The model achieved the following result on the dataset used for training:

Evaluation Metric

Result

Training Accuracy

100%

Samples Used

100

Classification Type

Binary Classification

Algorithm

Linear SVM

**Note:** The accuracy reported above is calculated using the same samples used to train the model. Therefore, it represents training accuracy and does not establish the model's performance on unseen data. A separate test dataset should be used for a more reliable generalization evaluation.

## 📷 Visualizations

The project generates two visual outputs:

1.  **SVM Decision Boundary:** Displays the Iris data points and the linear decision boundary separating the two classes.
2.  **Confusion Matrix:** Displays the classification results for the selected dataset.

These visualizations help connect the mathematical concepts behind SVM with the actual classification results.

<!-- Add your actual screenshots here after uploading them to this repository. Example: ![SVM Decision Boundary](images/svm_decision_boundary.png) ![Confusion Matrix](images/confusion_matrix.png) -->

## 🚀 Getting Started

Follow these steps to run the project locally.

### Prerequisites

Make sure you have installed:

-   Python 3.x
-   pip (Python package manager)

### 1. Clone the Repository

bash

```
git clone https://github.com/jvedant1001-ship-it/Machine-Learning-Lab.git

```

### 2. Navigate to the Project Directory

bash

```
cd Machine-Learning-Lab/Proj_04_SVM_IRIS_Dataset

```

### 3. Install Required Libraries

bash

```
pip install numpy matplotlib scikit-learn

```

### 4. Run the Python Script

Replace `<script_name>` with the actual Python filename in this folder.

bash

```
python <script_name>.py

```

The program will:

-   Train the Linear SVM classifier.
-   Display the Iris dataset and SVM decision boundary.
-   Generate and display the confusion matrix.
-   Print the confusion matrix and classification accuracy in the terminal.

## 🧠 Key Learnings

Through this project, I gained practical experience with:

-   Understanding the basic working principles of Support Vector Machines.
-   Learning how a linear decision boundary separates different classes.
-   Training a classification model using Scikit-learn.
-   Working with dataset features and target labels.
-   Visualizing classification results using Matplotlib.
-   Evaluating model predictions using confusion matrices and accuracy scores.

One of the most interesting learning experiences was understanding how the SVM decision boundary is calculated and how it separates the two classes visually.

## 🔮 Future Improvements

Some improvements I would like to explore in future versions include:

-   Implementing a train-test split to evaluate performance on unseen data.
-   Experimenting with different SVM kernels, such as RBF and Polynomial.
-   Comparing SVM with other classification algorithms.
-   Exploring additional datasets and classification problems.
-   Evaluating models using additional performance metrics.

## 👨‍💻 About Me

**Vedant Joshi**

B.Tech Computer Science and Engineering Student

I'm exploring Python, Computer Science, and Machine Learning through practical implementations and hands-on projects.

-   GitHub: @jvedant1001-ship-it
-   LinkedIn: Connect with me

## 🤝 Feedback & Collaboration

I'm continuously learning and improving my understanding of Machine Learning.

Suggestions, feedback, and recommendations are always welcome. If you have worked with SVM or similar classification algorithms, I'd love to learn from your experience.

----------

<p align="center"> <b>🌱 Learning by building. Growing through experimentation. One project at a time.</b> </p>
