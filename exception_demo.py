class Execeptiondemo:
    def divide(self):
        try:
            a=int(input("Enter Numerator:"))
            b=int(input("Enter Denominator:"))
            res=a/b
            print("Result:",res)
        except ZeroDivisionError:
            print("Division by Zero not possible")
        except ValueError:
            print("Error : Invalid datatype")
    def accesslist(self):
        try:
            l=[]
            n=int(input("Enter no of elements in list:"))
            for i in range(n):
                num=int(input("Enter element:"))
                l.append(num)
            index=int(input("Enter index:"))
            print("Element at index",index,"is",l[index])
        except ValueError:
            print("Error : Invalid datatype")
        except IndexError:
            print("Error : index is greater than length of list!")
    def accessdict(self):
        try:
            d={}
            n=int(input("Enter no of key-value pairs:"))
            for i in range(n):
                k=int(input("Enter key:"))
                v=int(input("Enter value:"))
                d[k]=v
            search=input("Enter key to find value:")
            print("Value:",d[search])
        except ValueError:
            print("Error : Invalid datatype")
        except KeyError:
            print("Error : Key not found")
o=Execeptiondemo()
print("Division")
o.divide()
print("Access List")
o.accesslist()
print("Access Dict")
o.accessdict()
