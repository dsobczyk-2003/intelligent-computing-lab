import pandas as pd
import numpy as np
from sklearn import svm
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

features = pd.read_csv('texture_features.csv', sep=',')
data = np.array(features)

X = (data[:, :-1]).astype('float64')
Y = data[:, -1]

print(X.shape)
print(Y.shape)
print(Y[0], Y[-1])

classifier = svm.SVC(gamma='auto')
x_train, x_test, y_train, y_test = train_test_split(X, Y, test_size=0.33)

classifier.fit(x_train, y_train)
y_pred = classifier.predict(x_test)

acc = accuracy_score(y_test, y_pred)
print(acc)

cm = confusion_matrix(y_test, y_pred)
print(cm)

ConfusionMatrixDisplay.from_estimator(classifier, x_test, y_test, cmap=plt.cm.Blues)
plt.show()
