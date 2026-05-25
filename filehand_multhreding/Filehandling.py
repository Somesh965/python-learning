'''Write a Python program using a context manager (with) to open a text file in
read mode, read the entire content using read(), and print the number of
characters in the file.'''
from fileinput import filename

'''with open("demo.tex","r") as f:
    print(len(f.read()))'''
'''Write a program that opens a file using a context manager, reads all lines 
using readlines(), and prints only the lines that contain more than 10 
characters. '''

# with open("demo.tex","r") as f:
#    print(f.readline())
#    for i in f:
#        print(i)

'''Write a program that creates a file and writes 3 lines using write(), reopens 
the same file in append mode, appends 2 more lines, and finally reads and prints 
the complete file content.'''



# with open("demo2.tex","w") as f:
#     f.write("wow ur so beautiful \nyou are my beside hostel \nyou are my crush\n")
# with open("demo2.tex","a") as f:
#     f.write("i want water\n i am going to my hostel")
# with open("demo2.tex","r") as f:
#     print(f.read())


'''Write a program that opens a file in read mode, reads the first 10 characters, 
prints the current cursor position using tell(), moves the cursor back to the 
beginning using seek(0), and reads the full content again.'''

# with open("demo2.tex","r") as f:
#     print(f.read())
#     print(f.tell())
#     print(f.seek(0))
#     print(f.seek(5))

'''Create a custom context manager using a class that opens a file in write mode 
in the __enter__ method, writes a line to the file, closes the file in the 
__exit__ method, and properly prints or logs any exception information received 
in __exit__'''


# class contextmanager:
#     def __init__(self,file,mode):
#         self.file=file
#         self.mode=mode
#     def __enter__(self):
#         self.file=open(self.file,self.mode)
#         self.file.write("the file is first line file\n")
#         return self.file
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         return self.file.close
#
# with contextmanager("demo3.tex","w") as file:
#     file.write("the second one file is python ")
#     print("fill is close")
#
#
# with open("demo3.tex","r") as file:
#         print(file.readlines())


# #OR
# class contextmanager:
#     def __enter__(self):
#         self.file=open("demo3.tex","w")
#         self.file.write("the file is first line file\n")
#         return self.file
#
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         return file.close
#
#
# with contextmanager() as file:
#     file.write("the second one file is python ")
#     print("file is close")
#
# with open("demo3.tex", "r") as file:
#     print(file.read())

'''Create a custom context manager using @contextmanager from the contextlib 
module that opens a file, yields the file object, and ensures the file is closed 
even if an exception occurs.'''

from contextlib import contextmanager
@contextmanager
def custommanger(filename,mode):
    with open(filename,mode) as f :
        yield f

with custommanger("test.txt","w") as f:
    f.write("hello")
with custommanger("test.txt","r") as f:
    print(f.read())
    










