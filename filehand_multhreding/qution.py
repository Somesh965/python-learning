'''import threading
import time

def background_task():
    while True:
        print("Running in background")
        time.sleep(0.5)

# create daemon thread
t = threading.Thread(target=background_task)
t.daemon = True
t.start()

print("Main thread sleeping for 2 seconds...")
time.sleep(2)

print("Main thread exiting...")'''


'''class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        try:
            self.file = open(self.filename, self.mode)
            return self.file
        except Exception as e:
            print("Error while opening file:", e)

    def __exit__(self, exc_type, exc_value, traceback):
        if self.file:
            self.file.close()

        if exc_type:
            print("Error while writing:", exc_value)

        if self.file.closed:
            print("File is closed")
        else:
            print("File is not closed")


try:
    user_input = input("Enter text: ")

    with FileManager("output.txt", "w") as f:
        f.write(user_input)

except Exception as e:
    print("Error:", e)'''


'''import math

def divide(a, b):
    return a / b

def square_root(x):
    return math.sqrt(x)



import calculator

try:
    a = float(input("Enter a: "))
    b = float(input("Enter b: "))
    x = float(input("Enter number for square root: "))

    result1 = calculator.divide(a, b)
    print("Division result:", result1)

    result2 = calculator.square_root(x)
    print("Square root:", result2)

    print("There are no errors")

except ZeroDivisionError:
    print("Error: Division by zero")

except ValueError:
    print("Error: Invalid input")

except Exception as e:
    print("Error:", e)'''