studentinfo ={
    "Rifat":{
        "location":"Rangpur",
        "University":"ULAB",
        "Subject":"CSE",
        "ID":"60",
        "Number":"012323123"
    },
"Atique":{
        "location":"Rajshahi",
        "University":"ULAB",
        "Subject":"CSE",
        "ID":"015",
        "Number":"0123231323"
},
    "year":"2002"
}

print(studentinfo["Rifat"]["ID"])
print(studentinfo["year"])

# x = studentinfo["Rifat"]["location"]
x=studentinfo.keys()
print(x)


print(studentinfo.values())

studentinfo["year"]=2004
print(studentinfo["year"])

# studentinfo.pop("Rifat")
# print(studentinfo)



# studentinfo.popitem()
print(studentinfo)

for i in studentinfo:
    print(i)


for j in studentinfo.values():
    print(j)


for k in studentinfo.items():
    print(k)


#copy dictionaries

studentinfo2 ={
    "sum1":10,
    "sum2":20,
    "sum3":30
}

copy1=studentinfo2.copy()
print(copy1)

p=dict(copy1)
print(p)



car={
    "brand":"Ford",
    "model":"Rifat",
    "year":1964
}


print(car.get("model"))

car["year"]=2020
print(car)    

