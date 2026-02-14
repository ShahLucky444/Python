'''dic={
    "table" :["a piece of furniture ","list of facts and figure"],
    "cat" : "a small animal"
    }
print(dic)'''


#set q1:-

'''sub={"python","java","c++","python","javascript","java","c++","c"}
print(len(sub))'''

#wap to enter marks of 3 subject from the user and store them in dictionary.start with an empty dictinary & add one by one.use subject as key and marks as value.
dic={}
sub=int(input("enter oob:"))
dic.update({"oob" : sub})

sub=int(input("enter dsa:"))
dic.update({"dsa" : sub})

sub=int(input("enter eng:"))
dic.update({"eng" : sub})

print(dic)
