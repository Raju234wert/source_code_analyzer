#write the fibanoice series for  f

def fun(n):
    a=0
    b=1
    
    for i in range(n):
        print(a)
        a,b=b,a+b
        

var=fun(4)
print(var)
