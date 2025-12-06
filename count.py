for file_idx in range(21501, 21511):
    file_name = str(file_idx)
    # file_name = '24722'
    in_f = open('data3/chirp_800_1000/txt_spec_800to1200/' + file_name + '.txt', 'r')

    num_of_digit = 0

    while True:
        c = in_f.read(1)
        if c == ' ':
            num_of_digit += 1
            # print(dx)
        elif c == '':
            break

    # if num_of_digit < 14800:
    print("current file:", file_name, num_of_digit)

    in_f.close()
    # break
