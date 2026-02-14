'''def luck(n):
    if (n==0):
        return
    print(n)
    show(n-1)

    luck(5)'''

#factorial with recorsion.
def fact(n):
    if (n==0 or n==1):
        return 1
    else:
        print(fact(n-1)*n)

        print(fact(3))
    
