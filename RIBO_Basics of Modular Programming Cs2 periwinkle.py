D = 42.105 #global variable

def main(S):# S is the input speed that gets passed into main()
    time_hours = D / S #used to find hours (H) and minutes (M) and is a local variable
    H = int(time_hours)
    M = round((time_hours - H) * 60)

    
    print("At", S, "km/h, it will take about", H, "hours and", M, "minutes to finish a marathon.")# Final output
    
S = float(input("Enter your average running speed (km/h): ")) #asking for  S which is a variable and a parameter

main(S)# is what runs to program
