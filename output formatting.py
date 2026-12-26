Python 3.14.8 (tags/v3.14.8:8e6e75d, Sep 30 2026, 18:19:33) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
print("Hello, python")
Hello, python
name="harshitha"
print(name)
harshitha
age=20
print(age)
20
print('single qoutes also wokes too')
single qoutes also wokes too
print(25)
25
print(3.14)
3.14
print("22""10""2006",sep"-")
SyntaxError: invalid syntax
>>> print("22""10""2006",sep="-")
22102006
>>> print("2006","10","22",sep="-")
2006-10-22
>>> print("a","b","c" ,sep="***")
a***b***c
>>> print("raga\tHarshitha")
raga	Harshitha
>>> print("hello",ends=" ")
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    print("hello",ends=" ")
TypeError: print() got an unexpected keyword argument 'ends'. Did you mean 'end'?
>>> print("hello",end=" ")
hello 
>>> 
>>> 
>>> print("world")
world
>>> print("hello",en=" ")
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    print("hello",en=" ")
TypeError: print() got an unexpected keyword argument 'en'. Did you mean 'end'?
>>> print("hello",end=" ")
hello 
>>> print("world")
world
>>> print("hello" end=" )
...       
SyntaxError: unterminated string literal (detected at line 1)
>>> print("hello" end=" ")
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> print("hello" ,end=" ")
hello 
>>> print("line 1"\n"line 2")
SyntaxError: unexpected character after line continuation character
>>> print("line 1\nline 2")
line 1
line 2
