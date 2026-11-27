"""
Assignment 10: Basic Python Programming

Programs chosen from each level (as allowed by the task sheet):
    Level 1  Basics (any 3)          : Q1, Q3, Q9
    Level 2  Conditionals (any 3)    : Q11, Q12, Q13
    Level 3  Loops (any 2)           : Q18, Q24
    Level 5  Strings (any 1)         : Q32
    Level 6  Lists (any 1)           : Q40
    Level 7  Functions (any 1)       : Q43
    Level 8  Dictionaries (any 1)    : Q47
    Level 9  File handling (any 1)   : Q53
    Level 10 Exceptions (any 1)      : Q58
"""

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ======================= Level 1: Basics =======================

# Q1. Print "Hello, World!"
def hello_world():
    print("Hello, World!")


# Q3. Area of a rectangle
def rectangle_area(length, width):
    return length * width


# Q9. Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# ======================= Level 2: Conditional statements =======================

# Q11. Positive, negative or zero
def check_sign(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"


# Q12. Leap year
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


# Q13. Grade based on marks
def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F (Fail)"


# ======================= Level 3: Loops =======================

# Q18. Factorial using a loop
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# Q24. Armstrong number (sum of each digit raised to the number of digits)
def is_armstrong(number):
    digits = str(number)
    power = len(digits)
    total = 0
    for d in digits:
        total += int(d) ** power
    return total == number


# ======================= Level 5: Strings =======================

# Q32. String palindrome
def is_palindrome(text):
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


# ======================= Level 6: Lists =======================

# Q40. Second largest element in a list
def second_largest(numbers):
    unique = list(set(numbers))
    if len(unique) < 2:
        return None
    unique.sort()
    return unique[-2]


# ======================= Level 7: Functions =======================

# Q43. GCD of two numbers (Euclid's algorithm)
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


# ======================= Level 8: Dictionaries =======================

# Q47. Frequency of characters in a string
def char_frequency(text):
    freq = {}
    for ch in text:
        if ch != " ":
            freq[ch] = freq.get(ch, 0) + 1
    return freq


# ======================= Level 9: File handling =======================

# Q53. Count the number of words in a file
def count_words_in_file(path):
    with open(path, "r") as f:
        content = f.read()
    return len(content.split())


# ======================= Level 10: Exception handling =======================

# Q58. Multiple exception handling
def safe_divide(a, b):
    try:
        result = int(a) / int(b)
    except ZeroDivisionError:
        return "Error: cannot divide by zero"
    except ValueError:
        return "Error: please enter numbers only"
    except TypeError:
        return "Error: wrong type of value"
    else:
        return f"Result = {result}"


# ======================= Main program =======================

def heading(text):
    print("\n" + "-" * 50)
    print(text)
    print("-" * 50)


if __name__ == "__main__":
    heading("Q1. Hello World")
    hello_world()

    heading("Q3. Area of a rectangle")
    print("Length = 12, Width = 5 -> Area =", rectangle_area(12, 5))

    heading("Q9. Celsius to Fahrenheit")
    for c in [0, 37, 100]:
        print(f"{c} C = {celsius_to_fahrenheit(c)} F")

    heading("Q11. Positive, negative or zero")
    for n in [15, -7, 0]:
        print(f"{n} is {check_sign(n)}")

    heading("Q12. Leap year")
    for y in [2024, 1900, 2000, 2026]:
        print(f"{y}: {'Leap year' if is_leap_year(y) else 'Not a leap year'}")

    heading("Q13. Grade based on marks")
    for m in [95, 83, 71, 64, 52, 38]:
        print(f"Marks {m} -> Grade {get_grade(m)}")

    heading("Q18. Factorial")
    for n in [0, 5, 10]:
        print(f"{n}! = {factorial(n)}")

    heading("Q24. Armstrong number")
    for n in [153, 370, 9474, 123]:
        print(f"{n}: {'Armstrong' if is_armstrong(n) else 'Not Armstrong'}")

    heading("Q32. String palindrome")
    for word in ["madam", "Nurses run", "python"]:
        print(f"'{word}': {'Palindrome' if is_palindrome(word) else 'Not a palindrome'}")

    heading("Q40. Second largest element in a list")
    nums = [12, 45, 7, 45, 33, 21]
    print(f"List: {nums} -> Second largest = {second_largest(nums)}")

    heading("Q43. GCD of two numbers")
    print("GCD of 48 and 18 =", gcd(48, 18))
    print("GCD of 101 and 10 =", gcd(101, 10))

    heading("Q47. Character frequency using a dictionary")
    text = "hello world"
    print(f"Text: '{text}'")
    print(char_frequency(text))

    heading("Q53. Count words in a file")
    sample_path = os.path.join(BASE_DIR, "sample.txt")
    with open(sample_path, "w") as f:
        f.write("Python is easy to learn.\nIt is used for web development, data science and AI.\n")
    print(f"Words in sample.txt: {count_words_in_file(sample_path)}")

    heading("Q58. Multiple exception handling")
    print("10 / 2   ->", safe_divide(10, 2))
    print("10 / 0   ->", safe_divide(10, 0))
    print("10 / 'a' ->", safe_divide(10, "a"))
    print("10 / None ->", safe_divide(10, None))
