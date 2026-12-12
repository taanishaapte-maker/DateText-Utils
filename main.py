
"""
DateText Utils - Main Program

This program demonstrates how to import and use
the functions available in datetext_utils.py.

It demonstrates both:
1. import module
2. from module import function

Project: Python Major Project - Case Study No. 22
"""

# ==========================================================
# IMPORT STYLE 1: IMPORT THE COMPLETE MODULE
# ==========================================================

import datetext_utils


# ==========================================================
# IMPORT STYLE 2: IMPORT INDIVIDUAL FUNCTIONS
# ==========================================================

from datetext_utils import (
    count_vowels,
    is_palindrome,
    word_statistics
)


# ==========================================================
# MAIN PROGRAM
# ==========================================================

def main():

    print("\n" + "=" * 55)
    print("             DATETEXT UTILS")
    print("       DATE AND TEXT UTILITY LIBRARY")
    print("=" * 55)

    print("\nWelcome to DateText Utils!")
    print("A simple library for date and text operations.")

    while True:

        print("\n" + "-" * 55)
        print("                 MAIN MENU")
        print("-" * 55)

        print("1. Calculate Age")
        print("2. Calculate Days Until Next Birthday")
        print("3. Count Vowels")
        print("4. Check Palindrome")
        print("5. Generate Word Statistics")
        print("6. Run All Demonstrations")
        print("7. Exit")

        print("-" * 55)

        choice = input("Enter your choice (1-7): ").strip()

        # --------------------------------------------------
        # OPTION 1: AGE CALCULATOR
        # Uses module.function() import style
        # --------------------------------------------------

        if choice == "1":

            print("\n--- AGE CALCULATOR ---")

            try:
                dob = input("Enter your date of birth (YYYY-MM-DD): ")

                age = datetext_utils.calculate_age(dob)

                print("Your age is:", age, "years")

            except (ValueError, TypeError) as error:
                print("Error:", error)

        # --------------------------------------------------
        # OPTION 2: NEXT BIRTHDAY CALCULATOR
        # Uses module.function() import style
        # --------------------------------------------------

        elif choice == "2":

            print("\n--- NEXT BIRTHDAY CALCULATOR ---")

            try:
                dob = input("Enter your date of birth (YYYY-MM-DD): ")

                days = datetext_utils.days_until_next_birthday(dob)

                if days == 0:
                    print("Happy Birthday! Today is your birthday!")

                else:
                    print("Days remaining until your next birthday:", days)

            except (ValueError, TypeError) as error:
                print("Error:", error)

        # --------------------------------------------------
        # OPTION 3: VOWEL COUNTER
        # Uses directly imported function
        # --------------------------------------------------

        elif choice == "3":

            print("\n--- VOWEL COUNTER ---")

            text = input("Enter a word or sentence: ")

            try:
                result = count_vowels(text)

                print("Input text:", text)
                print("Total vowels:", result)

            except TypeError as error:
                print("Error:", error)

        # --------------------------------------------------
        # OPTION 4: PALINDROME CHECKER
        # Uses directly imported function
        # --------------------------------------------------

        elif choice == "4":

            print("\n--- PALINDROME CHECKER ---")

            text = input("Enter a word or sentence: ")

            try:
                result = is_palindrome(text)

                if result:
                    print("Result: It is a palindrome.")

                else:
                    print("Result: It is not a palindrome.")

            except TypeError as error:
                print("Error:", error)

        # --------------------------------------------------
        # OPTION 5: WORD STATISTICS
        # Uses directly imported function
        # --------------------------------------------------

        elif choice == "5":

            print("\n--- WORD STATISTICS ---")

            text = input("Enter a sentence: ")

            try:
                stats = word_statistics(text)

                print("\nWORD ANALYSIS RESULTS")
                print("-" * 35)

                print("Total Words:", stats["total_words"])
                print("Total Characters:", stats["total_characters"])
                print("Total Vowels:", stats["vowels"])
                print("Total Consonants:", stats["consonants"])
                print("Longest Word:", stats["longest_word"])

            except TypeError as error:
                print("Error:", error)

        # --------------------------------------------------
        # OPTION 6: RUN ALL DEMONSTRATIONS
        # Demonstrates all five library functions
        # --------------------------------------------------

        elif choice == "6":

            print("\n--- COMPLETE LIBRARY DEMONSTRATION ---")

            sample_dob = "2005-08-15"
            sample_text = "Hello World"
            sample_palindrome = "Madam"
            sample_sentence = "Python is interesting"

            print("\n1. AGE CALCULATOR")
            print("Date of Birth:", sample_dob)
            print(
                "Age:",
                datetext_utils.calculate_age(sample_dob)
            )

            print("\n2. NEXT BIRTHDAY CALCULATOR")
            print(
                "Days remaining:",
                datetext_utils.days_until_next_birthday(sample_dob)
            )

            print("\n3. VOWEL COUNTER")
            print("Text:", sample_text)
            print("Vowels:", count_vowels(sample_text))

            print("\n4. PALINDROME CHECKER")
            print("Text:", sample_palindrome)
            print("Palindrome:", is_palindrome(sample_palindrome))

            print("\n5. WORD STATISTICS")

            stats = word_statistics(sample_sentence)

            for key, value in stats.items():
                print(f"{key.replace('_', ' ').title()}: {value}")

            print("\nAll five utilities executed successfully!")

        # --------------------------------------------------
        # OPTION 7: EXIT PROGRAM
        # --------------------------------------------------

        elif choice == "7":

            print("\nThank you for using DateText Utils!")
            print("Program closed successfully.")
            break

        else:

            print("\nInvalid choice!")
            print("Please enter a number between 1 and 7.")


# ==========================================================
# MAIN EXECUTION BLOCK
# ==========================================================

if __name__ == "__main__":
    main()
