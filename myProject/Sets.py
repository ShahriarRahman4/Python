from operator import itemgetter

Myset = {1,False,"String","String"}

print(Myset)
for i in Myset:
    print(i)
#check element
print(3 in Myset)

department={"CSE","EEE","BBA","MSJ","ENGLISH"}
department.add("ESS")
print(department)

for i in department:
    print(i)




#set update()
Myset={"Shahriar","Rahman","Rifat"}
set={1,2,3}

Myset.update(set)
print(Myset)

#Remove set item

set3={1,2,3,4,5,6}
set3.discard(4)
print(set3)


set3.pop()
print(set3)

set3.clear()
print(set3)



#union set

set1={1,2,3,4,5,6}
set2={"A","b","C"}

print(set1.union(set2))

#update uses in same way


fruits={"Apple","Mango","Banana"}
if "Apple" in fruits:
    print("Apple Found!!!")

fruits.add("Orange")
print(fruits)
