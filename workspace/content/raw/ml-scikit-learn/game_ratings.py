import pandas as pd

train = pd.read_csv("game_ratings_train.csv")
test = pd.read_csv("game_ratings_test.csv")
target_names = pd.read_csv("game_ratings_target_names.csv")["target_name"].values

x_train = train.drop(columns=["title", "Target"])
y_train = train["Target"]

x_test = test.drop(columns=["title", "Target"])
y_test = test["Target"]

print(x_train.shape)
print(x_test.shape)
print(target_names)

from sklearn.neighbors import KNeighborsClassifier

knn = KNeighborsClassifier()

knn.fit(X=x_train, y=y_train)

predicted = knn.predict(X=x_test)

expected = y_test.values

print(format(knn.score(x_test, y_test), ".2%"))

predicted = target_names[predicted - 1]
expected = target_names[expected - 1]

print(predicted[:20])
print(expected[:20])

wrong = [(p, e) for (p, e) in zip(predicted, expected) if p != e]

print(wrong)

from sklearn.metrics import confusion_matrix

confusion = confusion_matrix(y_true=expected, y_pred=predicted)

print(confusion)

import seaborn as sns
import matplotlib.pyplot as plt2

confusion_df = pd.DataFrame(data=confusion, index=target_names, columns=target_names)
axes = sns.heatmap(confusion_df, annot=True, cmap=plt2.cm.nipy_spectral_r)
plt2.show()
