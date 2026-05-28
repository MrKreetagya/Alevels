bst = [[-1,-1,-1] for x in range(20)]
free = 0
root = -1
def insert(val):
    global bst,free,root
    if free >= 20:
        return False
    else:
        if root == -1:
            root = 0
            bst[root][1] = val
            free = 1
        else:
            current = root
            bst[free][1] = val
            while True:
                if val < bst[current][1]:
                    if bst[current][0] == -1:
                        bst[current][0] = free
                        free = free + 1
                        return
                    current = bst[current][0]
                if val > bst[current][1]:
                    if bst[current][2] == -1:
                        bst[current][2] = free
                        free = free + 1
                        return
                    current = bst[current][2]

def inorder(current):
    if bst[current][0] != -1:
        inorder(bst[current][0])
    print(bst[current][1])
    if bst[current][2] != -1:
        inorder(bst[current][2])


def preorder(current):
    print(bst[current][1])
    if bst[current][0] != -1:
        preorder(bst[current][0])
    if bst[current][2] != -1:
        preorder(bst[current][2])

def postorder(current):
    if bst[current][0] != -1:
        postorder(bst[current][0])
    if bst[current][2] != -1:
        postorder(bst[current][2])
    print(bst[current][1])

insert(20)
insert(2)
insert(3)
insert(1)
print(bst)
inorder(0)






