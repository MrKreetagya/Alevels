global dataarray
dataarray = [0, 3, 4, 56, 67, 44, 43, 32, 31, 345, 45, 6, 54, 1]

def insert(val):
    global dataarray
    for i in range(0,len(val)):
        key = val[i]
        j = i-1
        while j>=0 and val[j]>key:
            val[j+1] =val[j]
            j=j-1
        val[j+1] = key

def Outputdataarray(val):
    output = ""
    for i in range(len(val)):
        output = output+ str(val[i]) + " "
    print(output)


def Search(lol, val):
    low = 0
    high = len(dataarray) - 1
    mid = 0
    while low <= high:
        mid = (high + low) // 2
        if lol[mid] < val:
            low = mid + 1
        else:
            if lol[mid] > val:
                high = mid - 1
            else:
                return mid
    return -1


def insertion(val):
    global dataarray
    for i in range(1,len(val)):
        key = val[i]
        j = i - 1
        while j>=0 and key < val[j]:
            val[j+1] = val[j]
            j = j - 1
        val[j+1] = key

insertion(dataarray)
print(dataarray)