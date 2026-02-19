#1st
a=input("enter a number")
def add(a,b):
    num=9
    try:
        print("summation")
        return a+b
        call =num/0
    except MemoryError:
        print("issue with adition in try")
    except Exception:# if this mentioned before any specific then here it will stop #but here we dont know still what is the error we are facing for that we need to 
        print("any exception not defined this error") #here i havent mentioned type error so it goes to Exception block 3if we dont mention it goes to Exception
add(a,3)



#2nd
d=input("enter a number")
def add(c,d):
    num=9
    try:
        print("summation")
        return c+d
    except MemoryError:
        print("issue with adition in try")
    except Exception as e:
        print("any exception not defined this error", e) #here in e we will get the exception from python
add(3,d)


#3rd
e=int(input("enter a number"))
try:
    def add(f,e):
        num=9
        print("summation")
        return f+e
    addition= add(3,e)
    print(addition)
except MemoryError:
    print("issue with adition in try")
except Exception as e:
    print("any exception not defined this error", e) #here in e we will get the exception from python
else:
    print("try block succesfully executed")  #instead of giving so many prints in try we can use else so that we will get to know all try is executed
finally:
    print("all tasks finished")  #finally runs every time after try–except–else,no matter whether an exception occurs or not.
    
    
#4th
e=int(input("enter a number"))
try:
    def add(f,e):
        num=0
        if num==0:
            raise Exception("our own exception") #here we are raising this error with raise and after that we are calling Exception with this eroor what we pass here that will go to e
        cal=100/num
        print(cal)
        
        print("summation")
        return f+e
    addition= add(3,e)
    print(addition)
except MemoryError:
    print("issue with adition in try")
except Exception as e:
    print("any exception not defined this error", e) #here in e we will get the exception from python
else:
    print("try block succesfully executed")  #instead of giving so many prints in try we can use else so that we will get to know all try is executed
finally:
    print("all tasks finished")  #finally runs every time after try–except–else,no matter whether an exception occurs or not.


#5th      
e =int(input("enter a number"))
try:
    def add(f,e):
        num=0
        if num==0:
            raise ZeroDivisionError("you passed the o value hence it is zero division error") #here we are raising this error with raise and after that we are calling Exception with this eroor what we pass here that will go to e
        cal=100/num
        print(cal)
        
        print("summation")
        return f+e
    addition= add(3,e)
    print(addition)
except MemoryError:
    print("issue with adition in try")
except ZeroDivisionError as z:
    print("issue with the division" , z)
except Exception as e:
    print("any exception not defined this error", e) #here in e we will get the exception from python
else:
    print("try block succesfully executed")  #instead of giving so many prints in try we can use else so that we will get to know all try is executed
finally:
    print("all tasks finished")  #finally runs every time after try–except–else,no matter whether an exception occurs or not.
       