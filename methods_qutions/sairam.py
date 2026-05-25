a=int(input())
b=int(input())
c=0
if(a>b):
    for i in range(a,b-1,-1):
        c=c+1
        if(c>1):
            print(end=", ")
        if(i>=0):
            print(5*i,end="")
        else:
            print("("+str(5*i)+")",end="")
    else:
        for i in range(a,b+1):
            c=c+1
            if(c>1):
                print(end=", ")
            if(i>=0):
                print(5*i,end="")
            else:
                print("("+str(5*i)+")",end="")