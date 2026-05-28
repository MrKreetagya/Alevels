global front, rear, queue
queue = [] #array with 50 elements (integer)
front = -1
rear = -1

def Enqueue(val):
    global queue, front, rear
    if rear == 49:
        return False
    else:
        rear = rear +1
        queue.append(val.strip())
        if front == -1:
            front = 0
        return True

def dequeue():
    global queue, front, rear
    if front==-1:
        return  -1
    else:
        if front==rear:
            val = queue[front]
            front= -1
            rear = -1
        else:
            val = queue[front]
            front+=1
        return  val

def Createqueue():
    global fn1, file,front, rear, queue
    fn1 = "QueueData.txt"
    try:
        file = open(fn1, "r")
        for x in file:
            status = Enqueue(x)
            if status == -1:
                print("Queue Full")
                return 0



    except IOError:
        return -1


Createqueue()
sum = 0
for i in range(50):
    val = int(dequeue())
    print(front)
    if val != -1:
        sum = sum + val

print(sum)