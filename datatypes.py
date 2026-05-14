Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#datatypes

a=10
type(a)
<class 'int'>

b=2.3
type(b)
<class 'float'>

>>> c=2+7j
>>> type(c)
<class 'complex'>
>>> 
>>> d=True
>>> type(d)
<class 'bool'>
>>> 
>>> e=10,2.8
>>> type(e)
<class 'tuple'>
>>> 
>>> f=4+8j,"Hi"
>>> type(f)
<class 'tuple'>
>>> 
>>> print(a)
10
>>> a=80
>>> print(a)
80
>>> 
>>> g=[10]
>>> type(g)
<class 'list'>
>>> print(g)
[10]
>>> 
>>> h={"hello"}
>>> type(h)
<class 'set'>

i={1:'hi',4:'hello'}
type(i)
<class 'dict'>
