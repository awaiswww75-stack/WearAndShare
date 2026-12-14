
def division():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        result = num1 / num2

    except ZeroDivisionError:
        print("Error: Number cannot be divided by zero.")

    except ValueError:
        print("Error: Please enter numeric values.")

    else:
        print("Result:", result)

    finally:
        print("Division operation completed.")


def list_example():
    try:
        numbers = [10, 20, 30, 40, 50]

        index = int(input("Enter list index: "))
        print("Value:", numbers[index])

    except IndexError:
        print("Error: Index does not exist.")

    except ValueError:
        print("Error: Enter a valid index.")

    else:
        print("List operation successful.")

    finally:
        print("List operation completed.")


def dictionary_example():
    try:
        student = {
            "name": "Awais",
            "age": 20,
            "department": "BSCS"
        }

        key = input("Enter key name: ")
        print("Value:", student[key])

    except KeyError:
        print("Error: Key not found.")

    else:
        print("Dictionary operation successful.")

    finally:
        print("Dictionary operation completed.")


def type_example():
    try:
        number = "Hello" + 10
        print(number)

    except TypeError:
        print("Error: Different data types cannot be combined this way.")

    else:
        print("Operation successful.")

    finally:
        print("Type checking completed.")


def file_example():
    try:
        file = open("student.txt", "r")
        content = file.read()
        print(content)
        file.close()

    except FileNotFoundError:
        print("Error: File does not exist.")

    else:
        print("File read successfully.")

    finally:
        print("File operation completed.")


def positive_number():
    try:
        number = int(input("Enter a positive number: "))

        if number <= 0:
            raise ValueError("Number must be greater than zero.")

    except ValueError as error:
        print("Error:", error)

    else:
        print("Valid number:", number)

    finally:
        print("Validation completed.")


def main():

    while True:

        print("\n===== EXCEPTION HANDLING =====")
        print("1. ZeroDivisionError")
        print("2. IndexError")
        print("3. KeyError")
        print("4. TypeError")
        print("5. FileNotFoundError")
        print("6. Raise ValueError")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                division()

            elif choice == 2:
                list_example()

            elif choice == 3:
                dictionary_example()

            elif choice == 4:
                type_example()

            elif choice == 5:
                file_example()

            elif choice == 6:
                positive_number()

            elif choice == 7:
                print("Program closed.")
                break

            else:
                print("Invalid choice. Select 1 to 7.")

        except ValueError:
            print("Error: Please enter a valid menu number.")

        finally:
            print("-" * 40)


if __name__ == "__main__":
    main()
