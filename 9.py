
import random
import time

def gen_otp_4():
    return f"{random.randint(0, 9999):04d}"

def verify_otp(guess, secret_otp):
    return guess == secret_otp

def brute_force_otp(secret_otp):
    tries = 0
    t0 = time.time()
    for i in range(10000):                
        guess = f"{i:04d}"
        tries += 1
        if verify_otp(guess, secret_otp):
            return guess, tries, time.time() - t0
    return None, tries, time.time() - t0 

if __name__ == "__main__":
    secret = gen_otp_4()
    print("Generated OTP (secret):", secret)

    found_pin, attempts_count, duration = brute_force_otp(secret)
    print("Found OTP:", found_pin)
    print("Attempts:", attempts_count)
    print("Time elapsed: {:.4f} seconds".format(duration))
