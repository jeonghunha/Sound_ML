# index_list = [3001, 13001, 23001, 33001, 34001, 35001, 36001, 37001, 38001]
index_list = [10001, 11001, 12001]
# index_list2 = ['styro_6', 'styro_12', 'styro_18', 'wood1', 'wood2', 'styro_2',
#               'concrete_5', 'concrete_10', 'concrete_15']
index_list2 = ['paper_4+concrete_5', 'paper_4+styro_6']
num_of_data = 100

for idx in range(0, len(index_list)):
    for file_idx in range(index_list[idx], index_list[idx] + num_of_data):
        file_name = str(file_idx)
        num_of_feature = '14760'

        # in_f = open('txt_file/' + file_name + '.txt', 'r')
        # out_f = open('train/train_' + num_of_feature + '_3labels(s6+w1.8+c5)_num_of_data.txt', 'a+t')
        in_f = open('txt_file/' + file_name + '.txt', 'r')
        out_f = open('data/train/train_' + num_of_feature + '_3labels(sc+cw+ws)_' + str(num_of_data) + '.txt', 'a+t')
        # out_f_test = open('test/test_' + data_num + '_9labels(s4+w2+c3).txt', 'a+t')
        # out_f_test = open('test/test_' + data_num + '_' + index_list2[idx] + '.txt', 'a+t')   # each label
        dx = 0
        # print("current file:", file_name)

        # if 40 < file_idx % 100 <= 50:  # test data
        # out_wr = out_f_test
        # else:  # train data
        # continue  each label
        out_wr = out_f;

        while True:
            c = in_f.read(1)
            if c == ' ':
                dx += 1

            out_wr.write(c)

            if dx == int(num_of_feature):
                out_wr.write('\n')
                break

        in_f.close()
        out_f.close()
        # out_f_test.close()

