

def challenge1():
    s="SC6{things_are_OOK}"
    str_real = "".join([(format(int(ord(char)),'#010b')[2:] + "0" * 3) for char in s])

    str_final = "1,1,1,0,0,0,1,0,0,0,0," + "".join([x + "," for x in str_real]) + "1,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0"
    print(str_final)
#challenge1()

def challenge2():
    s="SC6{hmm_freqy}"
    str_real = "".join([(format(int(ord(char)),'#010b')[2:] + "0" * 3) for char in s])
    str_final = "1,1,1,0,0,0,1,0,0,0,0," + "".join([x + "," for x in str_real]) + "1,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0"
    print(str_final)

challenge2()