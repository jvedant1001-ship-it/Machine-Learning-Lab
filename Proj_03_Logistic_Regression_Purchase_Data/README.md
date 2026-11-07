
# Logistic Regression - Car Purchase Prediction

> A machine learning project that uses Logistic Regression to predict whether a customer is likely to purchase a car based on their age and estimated salary.

## Table of Contents

- [About](#about)
- [Problem Statement](#problem-statement)
- [Dataset](#dataset)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Installation](#installation)
- [Usage](#usage)
- [Machine Learning Workflow](#machine-learning-workflow)
- [Model Evaluation](#model-evaluation)
- [Visualizations](#visualizations)
- [Troubleshooting](#troubleshooting)

## About

This project demonstrates the implementation of **Logistic Regression**, a supervised machine learning classification algorithm.

The model analyzes customer information, particularly age and estimated salary, to predict whether a person will purchase a new car.

The project uses a social network advertising dataset containing customer information and purchase history.

## Problem Statement

A company plans to launch an advertising campaign for its new car brand. The objective is to identify customers who are more likely to purchase a car.

Using historical customer data from a similar advertising campaign, a Logistic Regression model is developed to predict purchasing decisions.

The model can help identify potential customers based on their age and estimated salary.

## Dataset

The dataset used in this project is `Purchase_Logistic.csv`.

It contains 400 customer records with the following attributes:

| Column | Description |
| --- | --- |
| `userId` | Unique customer identifier |
| `gender` | Customer gender |
| `age` | Customer age |
| `estimatedsalary` | Customer estimated salary |
| `purchased` | Purchase decision (1 = Yes, 0 = No) |

### Input Features

- **Age:** Customer's age.
- **Estimated Salary:** Customer's estimated salary.

### Target Variable

- **Purchased:** Indicates whether the customer purchased the car.
  - `1` - Purchased.
  - `0` - Not purchased.

## Features

- Loads customer purchase data using Pandas.
- Selects age and estimated salary as input features.
- Applies feature scaling using StandardScaler.
- Splits the dataset into training and testing sets.
- Trains a Logistic Regression classification model.
- Predicts customer purchasing decisions.
- Calculates model accuracy.
- Generates a confusion matrix.
- Visualizes the purchase data and Logistic Regression results.
- Calculates sigmoid probabilities.

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Programming language |
| Pandas | Dataset loading and manipulation |
| NumPy | Numerical computations |
| Scikit-learn | Machine learning and model evaluation |
| Matplotlib | Data visualization |

## Project Structure

```text
Machine-Learning-Lab/
│
├── Proj_03_Logistic_Regression_Purchase_Data/
│   ├── Proj_03_Logistic_Regression_Purchase_Data.py
│   └── Purchase_Logistic.csv
│
└── README.md
