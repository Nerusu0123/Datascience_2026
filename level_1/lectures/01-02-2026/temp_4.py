#on emethod for exiting code sys
import sys
while True: #this is infinite loop hence it is while loop
    input_from_user= int(input( " 1  for addition ,  2 for substraction ,3 for exit"))
    if input_from_user==1:
        print("doing addition")
        break
    elif input_from_user==2:
        print("doing addition")
        break
    elif input_from_user==3: #when it is 3 it will exit because sys.exit()
        sys.exit()  
    else:
        print("none of the above","please choose form 1,2,3")  #if it is not 1,2,3 it keeps on printing infinite loop
        
        
        
#os._exit()
import sys
import os
while True: #this is infinite loop hence it is while loop
    input_from_user= int(input( " 1  for addition ,  2 for substraction ,3 for exit"))
    if input_from_user==1:
        print("doing addition")
        break
    elif input_from_user==2:
        print("doing addition")
        break
    elif input_from_user==3: #when it is 3 it will exit because sys.exit()
        os._exit(1)  #1tells the arugument #we can keep 0 or any number
    else:
        print("none of the above","please choose form 1,2,3")
print("out of loop")


