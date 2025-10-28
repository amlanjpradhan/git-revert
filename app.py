# Demo Python program

# Function to greet the user
def greet(name):
    print(f"Hello, {name}! Welcome to Python.")

# Main code
if __name__ == "__main__":
    user_name = input("Enter your name: ")
    greet(user_name)
    
    print("\nLet's count from 1 to 5:")
    for i in range(1, 6):
        print(i)

    # Conditional example
    number = int(input("\nEnter a number: "))
    if number % 2 == 0:
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")
