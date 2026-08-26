from utils import square, is_even, celsius_to_fahrenheit

def main():
    num = float(input("Enter a number: "))

    result_square = square(num)
    even_status = "even" if is_even(num) else "odd"
    fahrenheit = celsius_to_fahrenheit(num)

    print(f"Square: {result_square}")
    print(f"{num} is {even_status}")
    print(f"{num}°C is {fahrenheit}°F")

if __name__ == "__main__":
    main()