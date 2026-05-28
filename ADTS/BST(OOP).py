class node:
    def __init__(self,vdata):
        self.__nodedata = vdata
        self.__left = -1
        self.__right = -1
    def getleft(self):
        return self.__left
    def getdata(self):
        return self.__nodedata
    def getright(self):
        return self.__right
    def setleft(self,left):
        self.__left = left
    def setright(self,right):
        self.__right = right

node1 = node(10)
node2 = node(20)
node3 = node(5)
node4 = node(15)
node5 = node(7)

class tree:
    def __init__(self,first):
        self.__firstnode = first
    def getroot(self):
        return self.__firstnode
    def insert(self,nod):
        if self.getroot() == None:
            self.__firstnode = nod
        else:
            current = self.__firstnode
            while True:
                if nod.getdata() < current.getdata():
                    if current.getleft() != -1:
                        current = current.getleft()
                    else:
                        current.setleft(nod)
                        return
                else:
                    if current.getright() != -1:
                        current = current.getright()
                    else:
                        current.setright(nod)
                        return


def outputinorder(nod):
    if nod.getleft() != -1:
        outputinorder(nod.getleft())
    print(nod.getdata())
    if nod.getright() != -1:
        outputinorder(nod.getright())

lol = tree(node2)
lol.insert(node3)
lol.insert(node4)
lol.insert(node5)
outputinorder(node2)




