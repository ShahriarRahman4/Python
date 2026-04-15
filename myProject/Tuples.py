NewTuples = (1,2,3,"eshan",False)
print(NewTuples)
# print(NewTuples[-1])

#Range of index


print(NewTuples[0:3])


#Touple update
ThisTouple=["Shahriar","Rahman","Rifat"]
a=list(ThisTouple)
a.append("Rahman4")

ThisTouple=tuple(a)

print(ThisTouple)


#Unpack tuple
fruits=("apple","banana","cherry")
(a,b,c)=fruits
(*f,k)=fruits


print(c)
print(f)
print(k)

#tuple loop

# for i in fruits:
#     print(i)
for x in range(len(fruits)):
    print(fruits[x])


department=["CSE","EEE","BBA","MSJ","ENG","BANGLA"]

i=1

while i < len(department):
    print(department[i])
    i+=1



#tuple
num1 = (1,2,3,4,5,6,7)
num2 = (7,8,9,10)

num3 = num1+num2
num4=num1*4

print(num3)
print(num4)


indexing=department.index("ENG")
print(indexing)
