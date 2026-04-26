class Execeptiondemo:
def divide(self):
try:
a=int(input(&quot;Enter Numerator:&quot;))
b=int(input(&quot;Enter Denominator:&quot;))
res=a/b
print(&quot;Result:&quot;,res)
except ZeroDivisionError:
print(&quot;Division by Zero not possible&quot;)
except ValueError:
print(&quot;Error : Invalid datatype&quot;)
def accesslist(self):
try:

l=[]
n=int(input(&quot;Enter no of elements in list:&quot;))
for i in range(n):
num=int(input(&quot;Enter element:&quot;))
l.append(num)
index=int(input(&quot;Enter index:&quot;))
print(&quot;Element at index&quot;,index,&quot;is&quot;,l[index])
except ValueError:
print(&quot;Error : Invalid datatype&quot;)
except IndexError:
print(&quot;Error : index is greater than length of list!&quot;)
def accessdict(self):
try:
d={}
n=int(input(&quot;Enter no of key-value pairs:&quot;))
for i in range(n):
k=int(input(&quot;Enter key:&quot;))
v=int(input(&quot;Enter value:&quot;))
d[k]=v
search=input(&quot;Enter key to find value:&quot;)
print(&quot;Value:&quot;,d[search])
except ValueError:
print(&quot;Error : Invalid datatype&quot;)
except KeyError:
print(&quot;Error : Key not found&quot;)
o=Execeptiondemo()
print(&quot;Division&quot;)
o.divide()
print(&quot;Access List&quot;)
o.accesslist()
print(&quot;Access Dict&quot;)

o.accessdict()
