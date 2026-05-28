linkedlist = [[-1,1], [-1,2], [-1,3], [-1,4], [-1,5], [-1,6], [-1,7], [-1,8], [-1,9], [-1,10], [-1,11], [-1,12]]
free = 0
head = -1
def insertnode(val):
    global  free, head, linkedlist
    if free == -1:
        return False
    else:
        if head == -1:
            head = 0
            linkedlist[head][0] = val
            linkedlist[head][1] = -1
            free = 1
        else:
            linkedlist[free][0]= val
            node = free
            current = head
            while current != -1:
                prev = current
                current = linkedlist[current][1]
            linkedlist[prev][1] = node
            free = linkedlist[free][1]
            linkedlist[node][1] = -1


def traverse():
    current = head
    while current != -1:
        print(linkedlist[current][0])
        current = linkedlist[current][1]
        
def removenode(val):
    global free, head, linkedlist
    current = head
    prev = -1
    while current != -1:
        if linkedlist[current][0] == val:
            if prev == -1:
                head = linkedlist[current][1]
                linkedlist[current][1] = free
                free = current
                return True
            else:
                linkedlist[prev][1] = linkedlist[current][1]
                linkedlist[current][1] = free
                free = current
                return True
        prev = current
        current = linkedlist[current][1]

    return False

insertnode(20)
insertnode(20)
insertnode(20)
insertnode(20)
insertnode(20)
insertnode(20)
insertnode(20)
insertnode(20)
print(linkedlist,"\n")
removenode(20)
removenode(20)
removenode(20)
print(linkedlist,"\n",head,free)