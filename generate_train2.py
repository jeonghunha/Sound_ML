# 1000개중 test 100개 만드는 코드

# index_list = [3001, 13001, 23001, 33001, 34001, 35001, 36001, 37001, 38001]
index_list = [30241]    # 22201
# index_list2 = ['styro_6', 'styro_12', 'styro_18', 'wood1', 'wood2', 'styro_2',
#               'concrete_5', 'concrete_10', 'concrete_15']
# index_list2 = ['styro_6+concrete_5', 'styro_6+concrete_10', 'styro_6+concrete_15']

for idx in range(0, len(index_list)):
    for file_idx in range(index_list[idx], index_list[idx] + 10):
        file_name = str(file_idx)
        data_num = '401'    # 800~1200: 990, 800~1000: 495, 16k~24k: 11800
        # 2 smartphone, 800~1200: 401

        in_f = open('data4/chirp_800_1000/txt_spec_800to1200/' + file_name + '.txt', 'r')
        out_f = open('data4/chirp_800_1000/txt_spec_800to1200/test/train_' + data_num +
                     '_2device' + '_1labels(w)_10.txt', 'a+t')
        # out_f_test = open('data3/chirp_800_1000/txt_spec_800to1200/test/test_' + data_num +
        #                  '_2device' + '_1labels(w12_3cm)_10.txt', 'a+t')

        # out_f_test = open('test/test_' + data_num + '_' + index_list2[idx] + '.txt', 'a+t')   # each label
        dx = 0
        # print("current file:", file_name)

        out_wr = out_f
        '''
        if 4 < file_idx % 10 <= 6:  # test data
            out_wr = out_f_test
            # print(file_idx)
        else:  # train data
            continue  # each label
            # out_wr = out_f
        '''
        while True:
            c = in_f.read(1)
            if c == ' ':
                dx += 1

            # if out_wr == out_f:    ######
            out_wr.write(c)

            if dx == int(data_num):
                out_wr.write('\n')
                break

        in_f.close()
        out_f.close()
        # out_f_test.close()

