
import sys

def square(number):
    return number * number

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python square.py <number>")
        sys.exit(1)
    
    try:
        num = float(sys.argv[1])
        result = square(num)
        print(f"The square of {num} is {result}")
    except ValueError:
        print("Invalid input. Please provide a numeric value.")
        sys.exit(1)
