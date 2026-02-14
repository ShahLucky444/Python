'''book=("python")
for char in book:
    if(char=='h'):
        print("h found")
        break
    print(char)'''

'''list=[1,5,6,7,9,10,14,7,4,14]
x=14
i=0
for el in list:
    if(el==x):
        print("element found",i)
    i+=1'''
#print 100 to 1 no.
'''for i in range(100,0,-1):
    print(i)'''

#print th multiplication of n.
'''n=int(input("enter a number for multiplication:-"))
for i in range(1,11):
    print(n*i)'''
#wap tp find factorial.
n=int(input("enter no for fact:-"))
fact=1
for i in range(1,n+1):
    fact *=i
    print("factorial of n is:-",fact)
    
