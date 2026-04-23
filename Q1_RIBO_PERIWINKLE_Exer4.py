# Function is used to convert temperature to Celsius
def convert_to_celsius(temperature, unit):
    # If unit = 2 (Fahrenheit), convert to Celsius using formula
    if unit == 2:  # Fahrenheit
        celsius = (temperature - 32) * 5/9
    # If unit = 3 (Kelvin), convert to Celsius
    elif unit == 3:  # Kelvin
        celsius = temperature - 273.15
    # If unit = 1 (Celsius), no conversion needed
    else:  # Celsius
        celsius = temperature
    return celsius


# Function is used to determine the status of the temperature
def determine_temperature_status(celsius):
    # If below 0°C, too cold
    if celsius < 0:
        return "Too cold"
    # If between 0°C and 35°C, safe
    elif celsius <= 35:
        return "Safe temperature"
    # If above 35°C, too hot
    else:
        return "Too hot"


# Function is used to ask the user if they want to try again
def ask_try_again():
    # Keep asking until the user enters a valid answer
    while True:
        choice = input("Would you like to try again? (yes/no): ").lower()
        if choice in ["yes", "no"]:
            # Return True if "yes", False if "no"
            return choice == "yes"
        else:
            # If there is an invalid input, then show message and repeat the question
            print("That is an invalid answer. Please try again and choose from the choices (yes/no).")


# -------- Main Program --------
while True:
    print("\nChoose unit:")
    print("1. Celsius")
    print("2. Fahrenheit")
    print("3. Kelvin")

    unit = int(input("Enter 1, 2, or 3: "))

    if unit not in [1, 2, 3]:
        print("Invalid unit")
        if not ask_try_again():  # Asks to try again if input is invalid
            break
        else:
            continue

    temperature = float(input("Enter temperature: "))

    # Converts temperature to Celsius
    celsius = convert_to_celsius(temperature, unit)

    # Determines temperature status
    status = determine_temperature_status(celsius)

    # Prints result
    print(status)

    # Asks user if they want to try again
    if not ask_try_again():
        break
