'''dict={
    "name" : "shah lucky",
    "age" : 19,
    "cgpa" : 8.5,
    "sem" : 4
 }
dict["language known"]="hinglish"
print(dict)'''

#empty dictionary
'''mystud={}
mystud["name"]="bunny"
print(mystud)'''


#nested dictionary
'''student={
    "name" : "lucky",
    "subject" : {
        "java" : 80,
        "python" : 95,
        "html" : 70
        }
    }
print(student["subject"]["html"])'''

#dictionary methods
std={
    "name" : "shah lucky",
    "age" : 19,
    "cgpa" : 8.5,
    "sem" : 4
 }

'''print(std.keys()) #return all keys
print(std.values()) #return all values
print(std.items()) #return all(key,val)pair as tuples
print(std.get("cgpa")) #gives the key according to value'''
print(std.update({"hobby" : "learning"}))#insert the specific items to the dictionary
print(std)
