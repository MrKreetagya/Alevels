queue = [-1]*10
front = -1
rear = -1

def enqueue(val):
    global front, rear, queue
    if rear == 9:
        return False
    else:
        if front == -1:
            front = front +1
            rear = rear +1
            queue[rear] = val
        else:
            rear = rear+1
            queue[rear] = val
        return True

def dequeue():
    global front, rear, queue
    if front == -1:
        return False
    else:
        if front == rear:
            val = queue[front]
            front = front - 1
            rear = rear - 1
            return val
        else:
            val = queue[front]
            front = front +1
            return val