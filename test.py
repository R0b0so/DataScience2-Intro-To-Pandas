from math import e
import pandas

mydataset = {
    "Cars": ["BMW", "Volvo", "Ford"],
    "Passings": [3,7,2]
}

myvar = pandas.DataFrame(mydataset, index=["Type1", "Type2", "Type3"])

