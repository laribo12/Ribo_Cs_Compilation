# if a gangsta was good at math program
while True:
    
    try:
        
        age = int(input("Was good lil homie how old is you?"))
        
        if age <= 0:
            print("Ight you gotta enter you age an it gots to be a positive number my man.")
            #Making sure you get a positive number as an age
        else:
            break
    except ValueError:
        print("Hold up, wait a minute, something ain't right. You gotta enter a positive number word!.")
           # Restarts loop if an negative of invalid number was inputed

sumOfthenumbers = 0
#Adding th sumOfthenumbers

for i in range(1, age + 1):
    sumOfthenumbers += i


print("Ight so get this the sum of all number starting from 1 to you age which is", age, "is:", sumOfthenumbers)
#Prints out the age and sumOfthenumbers