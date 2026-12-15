while True:
    print("\n===== TEMPERATURE CONVERTER =====")
    print("1. Celsius")
    print("2. Fahrenheit")
    print("3. Kelvin")
    print("4. Exit")
    choice = input("Select original temperature unit (1-4): ")
    if choice == "4":
        print("Thank you for using Temperature Converter!")
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice! Please select 1, 2 or 3.")
        continue

    try:
        temperature = float(input("Enter temperature value: "))

        if choice == "1":
            if temperature < -273.15:
                print("Invalid temperature! Below absolute zero.")
                continue

            celsius = temperature
            fahrenheit = (celsius * 9/5) + 32
            kelvin = celsius + 273.15

        elif choice == "2":
            celsius = (temperature - 32) * 5/9

            if celsius < -273.15:
                print("Invalid temperature! Below absolute zero.")
                continue

            fahrenheit = temperature
            kelvin = celsius + 273.15

        elif choice == "3":
            if temperature < 0:
                print("Invalid temperature! Kelvin cannot be negative.")
                continue

            kelvin = temperature
            celsius = kelvin - 273.15
            fahrenheit = (celsius * 9/5) + 32

        print("\n===== CONVERSION RESULTS =====")
        print("Celsius:", round(celsius, 2), "°C")
        print("Fahrenheit:", round(fahrenheit, 2), "°F")
        print("Kelvin:", round(kelvin, 2), "K")

    except ValueError:
        print("Invalid input! Please enter a numeric value.")
