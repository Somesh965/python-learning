import os
import sys
from contextlib import contextmanager


def secure_opener(path, flags):
    return os.open(path, flags, 0o600)



class CustomFileManager:
    def _init_(self, filename, mode):
        self.filename = filename
        self.mode = mode

    def _enter_(self):
        print("Opening file (Custom Manager)")
        self.file = open(self.filename, self.mode, encoding="utf-8")
        return self.file

    def _exit_(self, exc_type, exc_val, exc_tb):
        print("Closing file (Custom Manager)")
        if self.file:
            self.file.close()



@contextmanager
def managed_file(filename, mode):
    print("Opening file (Decorator Manager)")
    f = open(filename, mode, encoding="utf-8")
    try:
        yield f
    finally:
        print("Closing file (Decorator Manager)")
        f.close()



def file_handling_demo():




    f = open(
        "demo.txt",
        mode="w+",
        buffering=1,
        encoding="utf-8",
        errors="strict",
        newline="\n"
    )

    # WRITE METHODS
    f.write("Line 1\n")
    f.writelines(["Line 2\n", "Line 3\n"])

    f.flush()

    print("Current position:", f.tell())
    f.seek(0)


    print("Read all:", f.read())

    f.seek(0)
    print("Readline:", f.readline())

    f.seek(0)
    print("Readlines:", f.readlines())

    # TRUNCATE
    f.truncate(10)

    f.close()



    with open("print_output.txt", "w") as f:
        print("Hello from print()", file=f)



    sys.stdin = open("print_output.txt", "r")
    print("Input read:", input())

    sys.stdin.close()



    fd = os.open("fd_demo.txt", os.O_WRONLY | os.O_CREAT)
    f = open(fd, "w", closefd=True)
    f.write("Written using file descriptor\n")
    f.flush()
    os.fsync(f.fileno())
    f.close()



    with open("secure.txt", "w", opener=secure_opener) as f:
        f.write("Secure file with 600 permission")



    with CustomFileManager("custom.txt", "w") as f:
        f.write("Using class-based context manager\n")



    with managed_file("decorator.txt", "w") as f:
        f.write("Using decorator-based context manager\n")



    with open("state.txt", "w+") as f:
        print("Readable:", f.readable())
        print("Writable:", f.writable())
        print("Seekable:", f.seekable())

        f.write("Testing state\n")
        f.seek(0)
        print("Content:", f.read())



    with open("demo.txt", "r") as f:
        for line in f:
            print("Iter:", line.strip())



if _name_ == "_main_":
    file_handling_demo()