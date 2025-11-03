import random

def check_random_bit(number):
    binary_str = ""
    n = number
    while n > 0:
        remainder = n % 2
        binary_str = str(remainder) + binary_str
        n = n // 2

    print(f"Binary equivalent of {number} is {binary_str}")

    position = random.randint(0, len(binary_str) - 1)
    print(f"Random position chosen: {position}")

    bit = binary_str[position]
    print(f"Bit at position {position} is: {bit}")

    if bit == '1':
        print("True (bit is 1)")
    else:
        print("False (bit is 0)")


if __name__ == "__main__":
    num = int(input("Enter an integer: "))
    check_random_bit(num)
