'''#100to1
i=100
while i>=1:
    print(i)
    i-=1
#table of n number
n=int(input("enter no. for table"))
i=1
while i<=10:
    print(n*i)
    i+=1
#list in sequence
stud=["lucky","bunny","hopper","noah","jim"]
i=0
while i<len(stud):
    print(stud[i])
    i+=1
#find the no.
num=(1,2,4,5,6,2,4,55,48,96)
x=2
i=0
while i<len(num):
    if(num[i]== x):
        print("found a",i)
    else:
        print("finding....")
    i+=1'''

i=0
while i<=10:
    if(i%2 !=0):
        i+=1
        continue
    
    print(i)
    i+=1
    
        
            
