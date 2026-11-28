for _ in range(int(input())):
    stack = []
    for _ in range(int(input())):
        s = input()
        if s=="SERVIR":
            if stack:
                print(stack.pop())
            else:
                print("VACIA")
        elif s=="MIRAR":
            if stack:
                print(stack[-1])
            else:
                print("VACIA")
        else:
            stack.append(int(s.split()[-1]))