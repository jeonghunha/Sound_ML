import numpy as np
from sklearn.neighbors import KNeighborsClassifier
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, GridSearchCV


def read_file(filename):
    xdata = []
    in_f = open(filename, 'r')
    for line in in_f:
        xdata.append(line.strip("\n").split())

    in_f.close()
    return xdata


train_data = np.array(read_file('data4/chirp_800_1000/txt_spec_800to1200/train/train_401_2device_3labels(p+c+w)_40.txt'))
# train_data = np.array(read_file('data/train/train_14760_3labels(sc+cw+ws)_80.txt'))
train_data = train_data.astype(np.float64)
# print(train_data.shape)
data_num = 40
y1 = [1 for n in range(data_num)]
y2 = [2 for n in range(data_num)]
y3 = [3 for n in range(data_num)]
# y4 = [4 for n in range(data_num)]
# y5 = [5 for n in range(data_num)]
# y6 = [6 for n in range(data_num)]

y1.extend(y2)
y1.extend(y3)
# y1.extend(y4)
# y1.extend(y5)
# y1.extend(y6)
y = np.array(y1)

y_train = y
X_train = train_data

test_data = np.array(read_file('data4/chirp_800_1000/txt_spec_800to1200/test/train_401_2device_1labels(w)_10.txt'))    # label 1
# test_data = np.array(read_file('data/test/test_14760_1labels(cw)_20.txt'))    # label 2
# test_data = np.array(read_file('data/test/test_14760_1labels(ws)_20.txt'))    # label 3
X_test = test_data

y_test = y_test = np.array([3 for n in range(10)])    # test data label, 1: styro6, sc
# y_test = y_test = np.array([2 for n in range(20)])    # test data label, 2: concrete5, cw
# y_test = y_test = np.array([3 for n in range(20)])    # test data label, 3: wood1.8, ws


# X_train, X_test, y_train, y_test = train_test_split(train_data, y, test_size=0.2, random_state=0)


nn = KNeighborsClassifier(n_neighbors=3)
nn.fit(X_train, y_train)

print("Accuracy: {}%".format(nn.score(X_test, y_test) * 100))
"""
k_list = range(1, 101)
accuracies = []
for k in k_list:
    classifier = KNeighborsClassifier(n_neighbors=k)
    classifier.fit(X_train, y_train)
    accuracies.append(classifier.score(X_test, y_test))
plt.plot(k_list, accuracies)
plt.xlabel("k")
plt.ylabel("Validation Accuracy")
plt.title("Spectrum Classifier Accuracy")
plt.show()
"""