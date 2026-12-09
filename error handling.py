#try, except, else, finally

'''a = 10
b = 5
try:
    print(a/b)
except:
    print("there is some error")'''

'''a = 20
b = 10
try:
    c = (a/b)
except:
    print("there is some error")
else:
    print(c)
finally:
    print("programmes end")'''

#how to catch specific expection

'''try:
    num = int(input("enter the no"))
    print(100/num)
except ZeroDivisionError:
    print("The denominator cannot be zero")
except ValueError:
    print("Please enter the correct value")'''

'''try:
    num = int(input("enter the no"))
    print(100/num)
except (ZeroDivisionError,ValueError):
 print("invalid input")'''


