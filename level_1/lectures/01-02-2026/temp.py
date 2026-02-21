import os 
try:
    file_path="temp/temp_3.txt"
    with open(file_path, "r+") as f:#with r+ we cannot create file error will come
          contents=f.read()
          print(contents)
except FileNotFoundError:
    print("file not found error") #now it will print this beacuse in try there is error 
    print("currentlocation of the path:" , os.getcwd())
except TypeError:# it will never got to this because above error in file not found error
    print("type error ")
except:  #this also wont work 
    print("mahesh")
print("hello mamma")
    
    
value_2=(input("enter a number"))  #it is still string
def add(val_0,value_2):
    try:
        return val_0 + value_2  #try will break because integer number we are not converting
    except:
        print("error in try handiling in except: type error")
        return val_0 + float(value_2) #now goes to except block #string 103 convert to float
sum= add(100,value_2)  
print(sum)
print("hello world")
print("try except block ended")
    
 
 
#  try:
#     risky code

# except SpecificError:
#     handle it

# except AnotherSpecificError:
#     handle it

# except Exception:
#     handle remaining errors (optional)
# except:
#     handle it  #last only except if not specific except and except

#except Exception:   ##here we dont know what error by python
#     handle this if it is not from previous exception but new exception not defined aslo it handles here
#excpet Execption as e:
#    we will know what type of error from python 
#else:
    #else will when all try run and it is succesful instead of giving so many prints in try to know executed or not we will know by else 
#finally:
    #run in all cases
    
    
#python basically gives the error . we basically catch the error eith except blocks

#if wwe want to throw an error instead of python and then we catch through except
#with raise mention the except block we need to mention this as e (eroor)

