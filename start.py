# Program to find the difference between two numbers

def find_difference(num1, num2):
    """
    Calculate the difference between two numbers
    Returns the absolute difference
    """
    difference = abs(num1 - num2)
    return difference

def main():
    print("=== Number Difference Calculator ===")
    print()
    
    try:
        # Take input from user
        print("Enter two numbers to find their difference:")
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        # Calculate difference
        result = find_difference(num1, num2)
        
        # Print the output
        print()
        print("--- Results ---")
        print(f"First number: {num1}")
        print(f"Second number: {num2}")
        print(f"Difference: {result}")
        print()
        
        # Additional information
        if num1 > num2:
            print(f"{num1} - {num2} = {num1 - num2}")
        else:
            print(f"{num2} - {num1} = {num2 - num1}")
            
    except ValueError:
        print("Error: Please enter valid numbers only!")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example with predefined numbers (4 and 5 as mentioned)
def example_calculation():
    print("\n=== Example Calculation ===")
    num1 = 4
    num2 = 5
    result = find_difference(num1, num2)
    
    print(f"Example: Difference between {num1} and {num2}")
    print(f"Result: {result}")
    print(f"Calculation: |{num1} - {num2}| = {result}")

if __name__ == "__main__":
    # Run the main program
    main()
    
    # Show example with numbers 4 and 5
    example_calculation()
    
    # Additional examples
    print("\n=== More Examples ===")
    examples = [(10, 3), (7.5, 2.5), (15, 20), (100, 100)]
    
    for num1, num2 in examples:
        diff = find_difference(num1, num2)
        print(f"Difference between {num1} and {num2} = {diff}")