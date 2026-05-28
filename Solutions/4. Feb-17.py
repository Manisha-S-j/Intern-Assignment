
# // Logic Builder
# // Description : Print numbers 1–50 with Fizz/Buzz logic and count occurrences using loops and functions.

def fizz_buzz(n):
    fizz_count = 0
    buzz_count = 0
    fizz_buzz_count = 0
    
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
            fizz_buzz_count += 1
        elif i % 3 == 0:
            print("Fizz")
            fizz_count += 1
        elif i % 5 == 0:
            print("Buzz")
            buzz_count += 1
        else:
            print(i)
    
    return fizz_count, buzz_count, fizz_buzz_count
# Running the FizzBuzz function for numbers 1 to 50
fizz_count, buzz_count, fizz_buzz_count = fizz_buzz(50)
# Printing the counts
print(f"Total Fizz: {fizz_count}")
print(f"Total Buzz: {buzz_count}")
print(f"Total FizzBuzz: {fizz_buzz_count}")

