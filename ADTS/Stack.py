stack = [-1]*10
top = -1
base = -1
def push(val):
    global stack, top, base
    if top == -1:
        top = 0
        base = 0
        stack[base] = val
        return  True
    else:
        if top == 9:
            return False
        else:
            top = top +1
            stack[top] = val
            return True

def pop():
    global stack, top, base
    if top == -1:
        return False
    else:
        if top == base:
            top = -1
            base = -1
            return stack[0]
        else:
            val = stack[top]
            top = top -1
            return val