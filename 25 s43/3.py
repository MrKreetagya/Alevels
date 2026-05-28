class node:
    def __init__(self,vdata):
        self.__TheData = vdata
        self.__NextNode = -1

    def GetNode(self):
        return self.__TheData
    def GetNext(self):
        return self.__NextNode
    def SetNextNode(self,vnode):
        self.__NextNode = vnode

class linkedlist:
    def __init__(self):
        self.Head = -1
    def InsertNode(self,num):
        nod = node(num)
        nod.SetNextNode(self.Head)
        self.Head = nod
    def traverse(self):
        result = ""
        current = self.Head
        while current != -1:
            result = (result + " " + str(current.GetNode()))
            current = data.GetNext()
        return result
    def delete(self,search):
        if self.Head == -1:
            return False
        else:
            current = self.Head
            prev = None
            while current != -1:
                if current.GetNode() == search:
                    if self.Head.GetNode() == search:
                        self.Head = current.GetNext()
                        return True
                    else:
                        prev.SetNextNode(current.GetNext())
                        return True
                prev = current
                current = current.GetNext()

            return False





