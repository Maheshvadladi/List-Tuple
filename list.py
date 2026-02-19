Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #list[]
>>> a=[3,4.5,"python",6+9j,True,False]
>>> print(a)
[3, 4.5, 'python', (6+9j), True, False]
>>> type(a)
<class 'list'>
>>> b=6
>>> type(b)
<class 'int'>
>>> b=[6]
>>> type(b)
<class 'list'>
>>> a=["python","java","c"]
>>> a.append("c++")
>>> print(a)
['python', 'java', 'c', 'c++']
>>> a.append("ml","ai")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    a.append("ml","ai")
TypeError: list.append() takes exactly one argument (2 given)
>>> a.append(["ml","ai"])
>>> a
['python', 'java', 'c', 'c++', ['ml', 'ai']]
>>> #extend()
>>> a.extend("html","css")
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    a.extend("html","css")
TypeError: list.extend() takes exactly one argument (2 given)
>>> a.extend(["html","css"])
>>> a
['python', 'java', 'c', 'c++', ['ml', 'ai'], 'html', 'css']
>>> #insert()
>>> a=["apple","banana","mango"]
>>> a.insert(1,"grapes")
>>> a
['apple', 'grapes', 'banana', 'mango']
a=["black","red","white","gold"]
a.index("white")
2
a.copy()
['black', 'red', 'white', 'gold']
b=a.copy()
b
['black', 'red', 'white', 'gold']
a=["biriyani","leg piece","coke"]
a.sort()
a
['biriyani', 'coke', 'leg piece']
b=[8,5,6,7,9,0]
b.sort()
b
[0, 5, 6, 7, 8, 9]
a=[7,9,"hello","python",4,2,0]
a.sort()
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    a.sort()
TypeError: '<' not supported between instances of 'str' and 'int'
b=[-8,-5,-2,0,-12,-1,-3]
b.sort()
b
[-12, -8, -5, -3, -2, -1, 0]
a=["ml","ai","ds","python"]
a.reverse()
a
['python', 'ds', 'ai', 'ml']
b=[1,2,3,5,6]
b.reverse()
b
[6, 5, 3, 2, 1]
#pop()
a=["html","ai","ds"]
a.pop()
'ds'
a
['html', 'ai']
a.pop("ai")
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    a.pop("ai")
TypeError: 'str' object cannot be interpreted as an integer
a.pop(1)
'ai'
a
['html']
a=["Hi","Bye","Goodbye"]
a.remove("Bye")
a
['Hi', 'Goodbye']
#len()
a="code"
len(a)
4
b=["code"]
len(b)
1
#count()
a=["sum","moon","star","sky"]
a.count("star")
1
a=["water","drink"]
a.clear()
a
[]
b=[]
b.append("juice")
b
['juice']
a=[9,1,5,2,8,4,6,3,7,0]
#[7,6,4,3,0,9,8,5,2,1]
a.clear()
a
[]
a.extend([7,6,4,3,0,9,8,5,2,1])
a
[7, 6, 4, 3, 0, 9, 8, 5, 2, 1]
a=[9,1,5,2,8,4,6,3,7,0]
a.reverse()
a
[0, 7, 3, 6, 4, 8, 2, 5, 1, 9]
a.pop(0)
0
a
[7, 3, 6, 4, 8, 2, 5, 1, 9]
a.pop(1)
3
a
[7, 6, 4, 8, 2, 5, 1, 9]
a.insert(3,3)
a
[7, 6, 4, 3, 8, 2, 5, 1, 9]
a.insert(4,0)
a
[7, 6, 4, 3, 0, 8, 2, 5, 1, 9]
a.insert(4,9)
a
[7, 6, 4, 3, 9, 0, 8, 2, 5, 1, 9]
a.pop(4)
9
a
[7, 6, 4, 3, 0, 8, 2, 5, 1, 9]
a.insert(5,9)
a
[7, 6, 4, 3, 0, 9, 8, 2, 5, 1, 9]
a.pop()
9
a
[7, 6, 4, 3, 0, 9, 8, 2, 5, 1]
a=[9,1,5,2,8,4,6,3,7,0]
a=[9,1,5,2,8]
b=[4,6,3,7,0]
b.sort()
b
[0, 3, 4, 6, 7]
b.reverse()
b
[7, 6, 4, 3, 0]
a.sort()
a
[1, 2, 5, 8, 9]
a.reverse()
a
[9, 8, 5, 2, 1]
c=list(a+b)
c
[9, 8, 5, 2, 1, 7, 6, 4, 3, 0]
c=list(b+a)
c
[7, 6, 4, 3, 0, 9, 8, 5, 2, 1]
