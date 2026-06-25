# Only using Function with arguments and with return type

def menu_driven():
    while True:
        print("Select from this menu: ")
        print("1. Sum of two numbers ")
        print("2. Check if a number is even or odd ")
        print("3. Find the Largest of three numbers ")
        print("4. Calculate Factorial ")
        print("5. Check prime number ")
        print("6. Calculate Simple Interest ")
        print("7. Reverse a String ")
        print("8. Count vowels in a string ")
        print("9. Sum of Digits ")
        print("10. Calculate area and parameter")
        print("11. Exit ")

        choice = int(input("Enter your choice: "))

        def sum_of_two_numbers():
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            return (num1 + num2)

        def check_even_odd():
            num = int(input("Enter a number: "))
            if num % 2 == 0:
                return f"{num} is even."
            else:
                return f"{num} is odd."

        def largest_of_three_numbers():
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            num3 = float(input("Enter third number: "))

            largest = max(num1, num2, num3)
            return f"The largest number is {largest}."

        def calculate_factorial():
            num = int(input("Enter a number: "))
            factorial = 1
            for i in range(1, num + 1):
                factorial *= i
            return f"The factorial of {num} is {factorial}."

        def check_prime_number():
            num = int(input("Enter a number: "))
            if num > 1:
                for i in range(2, int(num**0.5) + 1):
                    if (num % i) == 0:
                        return f"{num} is not a prime number."
                return f"{num} is a prime number."
            else:
                return f"{num} is not a prime number."

        def calculate_simple_interest():
            principal = float(input("Enter the principal amount: "))
            rate = float(input("Enter the rate of interest: "))
            time = float(input("Enter the time in years: "))

            simple_interest = (principal * rate * time) / 100
            return f"The simple interest is {simple_interest}."

        def reverse_a_string():
            text = input("Enter a string: ")
            return f"The reversed string is: {text[::-1]}"

        def count_vowels(text):
            vowels = "aeiouAEIOU"
            count = 0
            for char in text:
                if char in vowels:
                    count += 1
            return count

        def count_vowels_in_string():
            text = input("Enter a string: ")
            count = count_vowels(text)
            return f"Number of vowels in '{text}' is {count}."

        def sum_of_digits():
            num = int(input("Enter a number: "))
            num = abs(num)
            total = 0
            temp = num
            while temp > 0:
                total += temp % 10
                temp //= 10
            return f"The sum of digits of {num} is {total}."

        def calculate_area_perimeter():
            length = float(input("Enter the length of the rectangle: "))
            width = float(input("Enter the width of the rectangle: "))

            area = length * width
            perimeter = 2 * (length + width)
            return f"Area = {area}, Perimeter = {perimeter}"

        if choice == 1:
            print(sum_of_two_numbers())
        elif choice == 2:
            print(check_even_odd())
        elif choice == 3:
            print(largest_of_three_numbers())
        elif choice == 4:
            print(calculate_factorial())
        elif choice == 5:
            print(check_prime_number())
        elif choice == 6:
            print(calculate_simple_interest())
        elif choice == 7:
            print(reverse_a_string())
        elif choice == 8:
            print(count_vowels_in_string())
        elif choice == 9:
            print(sum_of_digits())
        elif choice == 10:
            print(calculate_area_perimeter())
        elif choice == 11:
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number between 1 and 11.")

        print()  # blank line for readability between menu loops


menu_driven()