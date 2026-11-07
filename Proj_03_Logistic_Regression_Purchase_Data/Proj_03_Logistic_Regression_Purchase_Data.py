
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import accuracy_score


import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

purchaseData = pd.read_csv(
    os.path.join(BASE_DIR, 'Purchase_Logistic.csv')
)

def sigmoid(x):
    return 1/(1 + np.exp(-x))


# Logistic Regression - Social Network Ads
# Predicting whether a person is going to purchase a new car
# based on age and estimated salary.

# Selecting the input and output data
X = purchaseData.iloc[:, [2, 3]]
Y = purchaseData.iloc[:, 4]

# Scaling the data
scaler = StandardScaler()
X = scaler.fit_transform(X)

# Splitting the data into training and testing sets
Xtrain, Xtest, Ytrain, Ytest = train_test_split(
    X, Y, test_size=0.20, random_state=0
)

# Creating and training the Logistic Regression model
logr = LogisticRegression()
logr.fit(Xtrain, Ytrain)

# Predicting the test data
Ypred = logr.predict(Xtest)

# Calculating accuracy
LRscore = accuracy_score(Ytest, Ypred)
print('Accuracy score of Logistic Regression is',
      100 * LRscore, '%\n')

# Plotting the original purchase data
plt.figure(1)
plt.scatter(X[:, 0], X[:, 1], c=Y, cmap='coolwarm')
plt.suptitle('Purchase Data')
plt.xlabel('Scaled Age')
plt.ylabel('Scaled Income')
plt.grid(True)
plt.axis('tight')
plt.show()

# Calculating sigmoid values
col = sigmoid(
    np.dot(X, np.transpose(logr.coef_)) + logr.intercept_
).flatten()

# Getting the model coefficients
cf = logr.coef_[0]
intercept = logr.intercept_[0]

# Calculating the decision boundary
xplot = np.arange(-2.5, 2.5, 0.01)
yplot = -(cf[0] * xplot + intercept) / cf[1]

# Plotting Logistic Regression results
plt.figure(2)
plt.scatter(X[:, 0], X[:, 1], c=col, cmap='coolwarm')
plt.plot(xplot, yplot, 'g')
plt.suptitle('Logistic Regression Purchase Data')
plt.xlabel('Scaled Age')
plt.ylabel('Scaled Income')
plt.grid(True)
plt.axis('tight')
plt.show()

# Generating confusion matrix
cmat = confusion_matrix(Ytest, Ypred)

print('Confusion matrix of Logistic Regression is\n',
      cmat, '\n')

# Displaying confusion matrix
disp = ConfusionMatrixDisplay(confusion_matrix=cmat)
disp.plot(cmap='Blues')
plt.title('Confusion Matrix - Logistic Regression')
plt.show()

# Predicting a new customer's purchase decision
newCustomer = [[35, 60000]]

# Scaling the new customer data
newCustomer = scaler.transform(newCustomer)

# Making prediction
newPrediction = logr.predict(newCustomer)

if newPrediction[0] == 1:
    print('The customer is likely to purchase a new car.')
else:
    print('The customer is not likely to purchase a new car.')

# Displaying prediction probability
probability = logr.predict_proba(newCustomer)
print('Purchase probability:',
      probability[0][1] * 100, '%')
