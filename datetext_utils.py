
"""
DateText Utils - Date and Text Utility Library

This module provides reusable functions for:
1. Age calculation
2. Next birthday calculation
3. Vowel counting
4. Palindrome checking
5. Word statistics

Author: Your Name
Project: Python Major Project - Case Study No. 22
"""

from datetime import date, datetime
import string


# ==========================================================
# 1. DATE INPUT VALIDATION
# ==========================================================

def validate_date(value):
    """
    Validate and convert a date input.

    Accepts:
    - datetime.date objects
    - datetime.datetime objects
    - Strings in YYYY-MM-DD format

    Returns a date object.
    """

    if isinstance(value, datetime):
        return value.date()

    if isinstance(value, date):
        return value

    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

    raise TypeError("Date must be a date object or a YYYY-MM-DD string.")


# ==========================================================
# 2. AGE CALCULATOR
# ==========================================================

def calculate_age(birth_date, today=None):
    """
    Calculate a person's age in completed years.

    Parameters:
        birth_date: Date of birth.
        today: Reference date (optional, useful for testing).

    Returns:
        Age in years.
    """

    birth_date = validate_date(birth_date)
    today = validate_date(today) if today is not None else date.today()

    if birth_date > today:
        raise ValueError("Birth date cannot be in the future.")

    # Handle February 29 birthdays in non-leap years.
    try:
        birthday_this_year = birth_date.replace(year=today.year)
    except ValueError:
        birthday_this_year = date(today.year, 2, 28)

    age = today.year - birth_date.year

    if today < birthday_this_year:
        age -= 1

    return age


# ==========================================================
# 3. NEXT BIRTHDAY CALCULATOR
# ==========================================================

def days_until_next_birthday(birth_date, today=None):
    """
    Calculate the number of days remaining until the next birthday.

    February 29 birthdays are observed on February 28
    in non-leap years.

    Parameters:
        birth_date: Date of birth.
        today: Reference date (optional, useful for testing).

    Returns:
        Number of days until the next birthday.
    """

    birth_date = validate_date(birth_date)
    today = validate_date(today) if today is not None else date.today()

    if birth_date > today:
        raise ValueError("Birth date cannot be in the future.")

    try:
        next_birthday = birth_date.replace(year=today.year)
    except ValueError:
        next_birthday = date(today.year, 2, 28)

    # If the birthday has already passed, use next year.
    if next_birthday < today:
        try:
            next_birthday = birth_date.replace(year=today.year + 1)
        except ValueError:
            next_birthday = date(today.year + 1, 2, 28)

    return (next_birthday - today).days


# ==========================================================
# 4. VOWEL COUNTER
# ==========================================================

def count_vowels(text):
    """
    Count the number of vowels in a given text.

    Vowels: a, e, i, o, u

    Returns:
        Total vowel count.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    vowels = "aeiou"

    count = sum(1 for char in text.lower() if char in vowels)

    return count


# ==========================================================
# 5. PALINDROME CHECKER
# ==========================================================

def is_palindrome(text):
    """
    Check whether a word or sentence is a palindrome.

    Ignores:
    - Uppercase and lowercase differences
    - Spaces
    - Punctuation

    Returns:
        True if palindrome, otherwise False.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    cleaned_text = "".join(
        char.lower()
        for char in text
        if char.isalnum()
    )

    if not cleaned_text:
        return False

    return cleaned_text == cleaned_text[::-1]


# ==========================================================
# 6. WORD STATISTICS
# ==========================================================

def word_statistics(text):
    """
    Analyse a given sentence and calculate:

    - Total number of words
    - Total number of characters
    - Number of vowels
    - Number of consonants
    - Longest word

    Character count includes spaces and punctuation.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    words = text.split()

    vowels = "aeiou"

    vowel_count = sum(
        1 for char in text.lower()
        if char in vowels
    )

    consonant_count = sum(
        1 for char in text.lower()
        if char.isalpha() and char not in vowels
    )

    # Remove punctuation around words for longest-word calculation.
    clean_words = [
        word.strip(string.punctuation)
        for word in words
    ]

    clean_words = [word for word in clean_words if word]

    longest_word = max(clean_words, key=len, default="")

    return {
        "total_words": len(words),
        "total_characters": len(text),
        "vowels": vowel_count,
        "consonants": consonant_count,
        "longest_word": longest_word
    }


# ==========================================================
# 7. MAIN TEST BLOCK
# ==========================================================

if __name__ == "__main__":

    print("=" * 50)
    print("       DATETEXT UTILS - LIBRARY TEST")
    print("=" * 50)

    # Test 1: Age Calculator
    print("\n1. AGE CALCULATOR")

    dob = "2005-08-15"

    print("Date of Birth:", dob)
    print("Age:", calculate_age(dob))

    # Test 2: Next Birthday
    print("\n2. NEXT BIRTHDAY CALCULATOR")

    print(
        "Days until next birthday:",
        days_until_next_birthday(dob)
    )

    # Test 3: Vowel Counter
    print("\n3. VOWEL COUNTER")

    sample_text = "Hello World"

    print("Text:", sample_text)
    print("Number of vowels:", count_vowels(sample_text))

    # Test 4: Palindrome Checker
    print("\n4. PALINDROME CHECKER")

    palindrome_text = "Madam"

    print("Text:", palindrome_text)
    print("Is palindrome:", is_palindrome(palindrome_text))

    # Test 5: Word Statistics
    print("\n5. WORD STATISTICS")

    sentence = "Python is interesting"

    statistics = word_statistics(sentence)

    for key, value in statistics.items():
        print(f"{key.replace('_', ' ').title()}: {value}")

    print("\n" + "=" * 50)
    print("       ALL TESTS COMPLETED")
    print("=" * 50)
