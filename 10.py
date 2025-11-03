

def karatsuba(num1, num2):
    if num1 < 10 or num2 < 10:
        return num1 * num2

    t = num1
    len1 = 0
    while t != 0:
        t = t // 10
        len1 += 1

    t = num2
    len2 = 0
    while t != 0:
        t = t // 10
        len2 += 1

    n_digits = max(len1, len2)
    half = n_digits // 2

    high1 = num1 // 10**half
    low1  = num1 % 10**half
    high2 = num2 // 10**half
    low2  = num2 % 10**half

    prod_high = karatsuba(high1, high2)   # ac
    prod_low  = karatsuba(low1, low2)     # bd
    prod_mid  = karatsuba(high1 + low1, high2 + low2) - prod_high - prod_low  # (a+b)(c+d)-ac-bd

    return prod_high * (10**(2 * half)) + prod_mid * (10**half) + prod_low

if __name__ == "__main__":
    print(karatsuba(789799, 46543))
