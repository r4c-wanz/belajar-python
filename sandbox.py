input1 = int(input("Input ke 1: "))
if input1 == 1 or input1 == 0:
    print("putih")
    input2 = int(input("Input ke 2: "))
    if input2 == 1 or input2 == 0:
        if input1 == input2:
            print("kuning")
        else:
            print("putih")
        input3 = int(input("Input ke 3: "))
        if input3 == 1 or input3 == 0:
            if input1 == input2:
                print("putih")
            else:
                print("kuning")
        else:
            print("kesalahan")
    else:
        print("kesalahan")
else:
    print("kesalahan")
