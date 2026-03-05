from math import e
import pandas

mydataset = {
    "Fish": ["Red Snapper", "Herring", "Sea Bass"],
    "Amount Caught": [4,13,4]
}

x = pandas.DataFrame(mydataset, index=["Fish 1","Fish 2","Fish 3"])
print(x)

print("Activity 2")
a=[1,5,9]
z=pandas.Series(a)
print(z)

print("Activity 3")
b = pandas.Series(a,index=["p","R","T"])
print(b,type(b))

print("Activity 4")
data={
    "calories":{420,380,390},
    "duration":[50,40,45],
}
df = pandas.DataFrame(data)
print(df)


