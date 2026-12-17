import datetime
import math
import random
import uuid
import string
import time

import file_operations as fo

# Main Menu
while True:
    print("\n===== Multi-Utility Toolkit =====")
    print("1. Datetime and Time Operations")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate Unique Identifiers (UUID)")
    print("5. File Operations")
    print("6. Explore Module Attributes (dir())")
    print("7. Exit")

    choice = input("Enter your choice: ")

    # 1. Datetime Operations
    if choice == "1":
        while True:
            print("\nDatetime and Time Operations:")
            print("1. Display current date and time")
            print("2. Difference between two dates")
            print("3. Format date")
            print("4. Stopwatch")
            print("5. Countdown Timer")
            print("6. Back to Main Menu")

            ch = input("Enter your choice: ")

            if ch == "1":
                print("Current Date and Time:",
                      datetime.datetime.now())

            elif ch == "2":
                d1 = input("Enter first date (YYYY-MM-DD): ")
                d2 = input("Enter second date (YYYY-MM-DD): ")

                date1 = datetime.date.fromisoformat(d1)
                date2 = datetime.date.fromisoformat(d2)

                print("Difference:", abs((date2-date1).days), "days")

            elif ch == "3":
                d = datetime.datetime.now()
                print("Formatted Date:", d.strftime("%d-%m-%Y"))

            elif ch == "4":
                input("Press Enter to start stopwatch")
                start = time.time()
                input("Press Enter to stop stopwatch")
                end = time.time()
                print("Time:", round(end-start, 2), "seconds")

            elif ch == "5":
                seconds = int(input("Enter seconds: "))
                while seconds > 0:
                    print(seconds)
                    time.sleep(1)
                    seconds -= 1
                print("Time's up!")

            elif ch == "6":
                break

    # 2. Mathematical Operations
    elif choice == "2":
        while True:
            print("\nMathematical Operations:")
            print("1. Calculate Factorial")
            print("2. Solve Compound Interest")
            print("3. Trigonometric Calculations")
            print("4. Area of Geometric Shapes")
            print("5. Back to Main Menu")

            ch = input("Enter your choice: ")

            if ch == "1":
                n = int(input("Enter a number: "))
                print("Factorial:", math.factorial(n))

            elif ch == "2":
                p = float(input("Enter principal amount: "))
                r = float(input("Enter rate of interest (%): "))
                t = float(input("Enter time (years): "))

                amount = p * (1 + r/100) ** t
                print("Compound Interest:", round(amount-p, 2))
                print("Total Amount:", round(amount, 2))

            elif ch == "3":
                angle = float(input("Enter angle in degrees: "))
                rad = math.radians(angle)

                print("Sin:", math.sin(rad))
                print("Cos:", math.cos(rad))
                print("Tan:", math.tan(rad))

            elif ch == "4":
                print("1. Circle")
                print("2. Rectangle")
                print("3. Square")

                s = input("Choose shape: ")

                if s == "1":
                    r = float(input("Enter radius: "))
                    print("Area:", math.pi*r*r)

                elif s == "2":
                    l = float(input("Enter length: "))
                    b = float(input("Enter breadth: "))
                    print("Area:", l*b)

                elif s == "3":
                    a = float(input("Enter side: "))
                    print("Area:", a*a)

            elif ch == "5":
                break

    # 3. Random Data Generation
    elif choice == "3":
        while True:
            print("\nRandom Data Generation:")
            print("1. Generate Random Number")
            print("2. Generate Random List")
            print("3. Create Random Password")
            print("4. Generate Random OTP")
            print("5. Back to Main Menu")

            ch = input("Enter your choice: ")

            if ch == "1":
                print(random.randint(1, 100))

            elif ch == "2":
                print([random.randint(1, 100) for i in range(5)])

            elif ch == "3":
                length = int(input("Enter password length: "))
                if length > 0:
                    chars = string.ascii_letters + string.digits + "!@#$%"
                    password = ''.join(
                        random.choice(chars) for i in range(length))
                    print("Generated Password:", password)
                else:
                    print("Invalid length")

            elif ch == "4":
                otp = random.randint(100000, 999999)
                print("Generated OTP:", otp)

            elif ch == "5":
                break

    # 4. UUID Generation
    elif choice == "4":
        print("Generated UUID:", uuid.uuid4())

    # 5. File Operations
    elif choice == "5":
        while True:
            print("\nFile Operations:")
            print("1. Create a new file")
            print("2. Write to a file")
            print("3. Read from a file")
            print("4. Append to a file")
            print("5. Back to Main Menu")

            ch = input("Enter your choice: ")

            try:
                if ch == "1":
                    fo.create_file()
                elif ch == "2":
                    fo.write_file()
                elif ch == "3":
                    fo.read_file()
                elif ch == "4":
                    fo.append_file()
                elif ch == "5":
                    break
                else:
                    print("Invalid choice")

            except FileNotFoundError:
                print("File not found!")

    # 6. Explore Module Attributes
    elif choice == "6":
        module = input("Enter module name (math/random): ")

        if module == "math":
            print("Available Attributes:", dir(math)[:20])
        elif module == "random":
            print("Available Attributes:", dir(random)[:20])
        else:
            print("Module not available")

    # 7. Exit
    elif choice == "7":
        print("Thank you for using Multi-Utility Toolkit!")
        break

    else:
        print("Invalid choice!")
