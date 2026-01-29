# Task 9: Exception Handling & Logging

import logging

# Configure logging
logging.basicConfig(
    filename="error_log.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

print("=== Exception Handling & Logging Demo ===")

def divide_numbers():
    try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        result = a / b
        print("Result:", result)

    except ZeroDivisionError as e:
        print("Error: Cannot divide by zero!")
        logging.error("ZeroDivisionError occurred: %s", e)

    except ValueError as e:
        print("Error: Please enter valid integers!")
        logging.error("ValueError occurred: %s", e)

    except Exception as e:
        print("Unexpected error occurred!")
        logging.error("Unexpected error: %s", e)

    else:
        print("Division successful!")

    finally:
        print("Execution completed.\n")


def list_access():
    try:
        numbers = [10, 20, 30]
        index = int(input("Enter index to access (0-2): "))
        print("Value:", numbers[index])

    except IndexError as e:
        print("Error: Index out of range!")
        logging.error("IndexError occurred: %s", e)

    except Exception as e:
        print("Unexpected error occurred!")
        logging.error("Unexpected error: %s", e)

    finally:
        print("List access operation completed.\n")


def custom_error_demo():
    try:
        age = int(input("Enter your age: "))
        if age < 0:
            raise ValueError("Age cannot be negative!")
        print("Age entered:", age)

    except ValueError as e:
        print("Custom Error:", e)
        logging.error("Custom ValueError: %s", e)

    finally:
        print("Custom error demo completed.\n")


# Run demos
divide_numbers()
list_access()
custom_error_demo()

print("Task 9 completed successfully.")
print("Check 'error_log.txt' for logged errors.")
