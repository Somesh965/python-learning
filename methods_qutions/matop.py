'''Create a class MathOps with a static method is_even(num) that returns True if the number is even.
Then call it both from the class and an instance.'''


class mathOps:
    @staticmethod
    def is_even(num):
        if(num%2==0):
            return True
        else:
            return  False
call=mathOps.is_even(8)
print(call)