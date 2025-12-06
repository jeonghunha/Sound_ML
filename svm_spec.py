import numpy as np
from sklearn import svm
from sklearn.model_selection import train_test_split, GridSearchCV

# file_name = 'train/train_14760_10labels(s4+w2+c3+p1).txt'
# file_name = 'data2/chirp_16k_24k/txt_spec_16kto24k/train/train_11600_4labels(s6+c5+w1.8+s2)_80.txt'
file_name = 'data4/chirp_800_1000/txt_spec_800to1200/train/train_401_2device_3labels(p+c+w)_40.txt'
# file_name = 'train/train_14760_3labels(sc+cw+ws)_100.txt'


def read_file(filename):
    xdata = []
    in_f = open(filename, 'r')
    for line in in_f:
        xdata.append(line.strip("\n").split())

    in_f.close()
    return xdata


train_data = np.array(read_file(file_name))
print("train data shape:", train_data.shape)

# label: 6, 12, 18 or else
# data_num = 900
data_num = 40
num_of_labels = int(train_data.shape[0] / data_num)
print("num of train data labels:", num_of_labels)

yy = []
# yy = num_of_labels
"""
12 labels
    1: s6cm
    2: s12cm
    3: s18cm
    4: wood1
    5: wood2
    6: styro 2cm
    7: s6cm + wood1
    8: s12cm + wood1
    9: s18cm + wood1
    10: c5cm
    11: c10cm
    12: c15cm

10 labels (s4+w2+c3+p1)
    1: s6cm
    2: s12cm
    3: s18cm
    4: wood1
    5: wood2
    6: styro 2cm
    7: c5cm
    8: c10cm
    9: c15cm
    10: p 약4cm
    
train/train_14760_3labels(s6+w1.8+c5).txt
    1: styro6
    2: wood1.8
    3: concrete5
    
train/train_14760_3labels(sc+cw+ws)_100.txt.txt

    1: styro6+concrete5
    2: concrete5+wood1.8
    3: wood1.8+styro6 
"""

# train data label
for dx in range(1, num_of_labels+1):
    yy_tmp = [dx for n in range(data_num)]
    yy.extend(yy_tmp)

# y = np.array(y1)
y = np.array(yy)

# X_train, X_test, y_train, y_test = train_test_split(train_data, y, test_size=0.2, random_state=77)
# X_train, X_test, y_train, y_test = train_test_split(train_data, y, test_size=0.2, shuffle=False)

# test_data = np.array(read_file('data/test/test_6labels_20_a.txt'))

test_data = np.array(read_file('data4/chirp_800_1000/txt_spec_800to1200/test/train_401_2device_1labels(w)_10.txt')) # label 1 # read test data
# test_data = np.array(read_file('data2/chirp_16k_24k/txt_spec_16kto24k/test/test_11600_1labels(c5)_20.txt'))    # label 2
# test_data = np.array(read_file('data2/chirp_16k_24k/txt_spec_16kto24k/test/test_11600_1labels(w1.8)_20.txt'))    # label 3
# test_data = np.array(read_file('data2/chirp_16k_24k/txt_spec_16kto24k/test/test_11600_1labels(s2)_20.txt'))    # label 4

# y_test = np.array([3 for n in range(100)])    # test data label
y_test = np.array( [3 for n in range(10)] )    # test data label
# test_data = X_test  # split 사용

print("test data shape:", test_data.shape)

# kernel: linear, sigmoid, rbf, poly
clf = svm.SVC(kernel='linear', C=0.5, gamma=0.0001)
# clf.fit(X_train, y_train)   # split 사용
clf.fit(train_data, y)    # split 사용X


clf_predicted = clf.predict(test_data)
print(clf_predicted)

# print("Accuracy: {}%".format(clf.score(X_test, y_test) * 100))
print("Accuracy: {}%".format(clf.score(test_data, y_test) * 100))


unique, counts = np.unique(clf_predicted, return_counts=True)
label_dict = dict(zip(unique, counts))
print(label_dict)


"""
# grid search
param_grid = {'C': [0.1, 10], 'gamma': [0.001, 0.0001]}
clf_grid = GridSearchCV(svm.SVC(), param_grid, verbose=1)
clf_grid.fit(X_train, y_train)

print("Best Parameters:\n", clf_grid.best_params_)
print("Best Estimators:\n", clf_grid.best_estimator_)
"""