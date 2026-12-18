list = [5,4,1,8]
sorted = False
while sorted == False:
    num_swaps = 0
    for  i in range (len(list)-1):
        if list[i-1] > list[i]:
            tmp = list[i-1]
            list[i-1] = list[i]
            list[i] = tmp
            num_swaps = num_swaps + 1
    if num_swaps == 0 :
        sorted = True
    else :
        sorted = False



