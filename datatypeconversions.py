Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#data conversions

#int
int(10)
10

int(4.8)
4

int("Hello")
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    int("Hello")
ValueError: invalid literal for int() with base 10: 'Hello'

int(5+9j)
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    int(5+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'

int(True)
1
int(False)
0

#float

float(10)
10.0
float(8.9)
8.9
float("hello")
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    float("hello")
ValueError: could not convert string to float: 'hello'
float(8+7j)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    float(8+7j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0

#str

str(10)
'10'
str(10.8)
'10.8'
str("hello")
'hello'
str(8+9j)
'(8+9j)'
str(True)
'True'
str(False)
'False'

#complex

complex(10)
(10+0j)
complex(10.8)
(10.8+0j)
complex("hello")
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    complex("hello")
ValueError: complex() arg is a malformed string
complex(10+6j)
(10+6j)
complex(True)
(1+0j)
complex(False)
0j

#bool

bool(10)
True
bool(10.8)
True
bool("hello")
True
bool(4+8j)
True
bool(True)
True
bool(False)
False


int(20.0,True)
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    int(20.0,True)
ValueError: int() base must be >= 2 and <= 36, or 0
>>> 
>>> float(10,21.8)
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    float(10,21.8)
TypeError: float expected at most 1 argument, got 2
>>> 
>>> int(21.8,10)
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    int(21.8,10)
TypeError: int() can't convert non-string with explicit base
>>> 
>>> str(10,40.8)
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    str(10,40.8)
TypeError: str() argument 'encoding' must be str, not float
>>> 
>>> str(10,11)
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    str(10,11)
TypeError: str() argument 'encoding' must be str, not int
>>> 
>>> complex(10j)
10j
