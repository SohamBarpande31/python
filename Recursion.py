#when function call itself
def show(n):
    if(n==0):  #Base Case(stopping condition)
        return
    print(n)
    show(n-1)

show(5)    #if we want to print 5,4,3,2,1  like this without loop using recursion then we do this way

#factorial using recursion
def fact(n):
    if(n==1 or n==0):
        return 1
    else:
        return n*fact(n-1)

print(fact(5))  