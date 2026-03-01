a = int(input("Enter your age"))

#if statement 1(independent)
if(a%2==0):
    print("a is even")

#if statement 2 (independent)  
if(a>=18):
    print("You are above the age of consent")
    
elif(a<0):
    print("You are entering an invalid negative age")

elif(a==0):
    print("You are entering 0 which is invalid")

else:
    print("You are below the age of consent")

#executes independently
print("End of program")