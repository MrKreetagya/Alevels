queue = [-1]*10
numofitems = 0
front = -1
rear = -1

def enqueue(val):
    global front, rear, queue,numofitems
    if numofitems == 10:
        return False
    else:
        if front == -1:
            front = front +1
            rear = rear +1
            queue[rear] = val
            numofitems = numofitems + 1
        else:
            if rear == 9:
                rear = 0
                queue[rear] = val
                numofitems = numofitems+1

            else:
                rear = rear + 1
                queue[rear] = val
                numofitems = numofitems + 1
        return True

def dequeue():
    global front, rear, queue,numofitems
    if front == -1:
        return False
    else:
        if front == rear:
            val = queue[front]
            front = front - 1
            rear = rear - 1
            numofitems = numofitems - 1
            return val
        else:
            val = queue[front]
            if front == 9:
                front  = 0
            else:
                front = front + 1
            numofitems = numofitems - 1
            return val