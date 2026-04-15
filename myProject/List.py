list=[1,2,3]
print(list)

list[0]=10
print(list)

list2=["Rifat","Shifat","Antor"]
print(list2)


list3=[True,True,False]
print(type(list3))
print(list3)

#Access List item

random=["Hello","to","python","world"]
print(random[1])

#change list item

random[3]="land"
print(random)


#append
random.append("Rahman4")
print(random)


#insert
random.insert(1,"welcome")
print(random)

#remove
NewList=["Shah","riar","rah","man","rifat"]

NewList.remove("rifat")
print(NewList)


#The pop(_) method removes the specified index
NewList.pop(1)
print(NewList)

#pop() funtion removes the last item
NewList.pop()
print(NewList)


#the del keyword also removes the specified index
del NewList[0]
print(NewList)


#Clear all elements from the list

NewList.clear()
print(NewList)


