# DateText Utils – Analytical Note

**Python Major Project – Case Study No. 22**

---

## 1. Introduction

DateText Utils is a Python-based utility library developed to perform common date-related calculations and text-processing operations.

The main purpose of this project is to demonstrate the practical implementation of modular programming in Python.

Instead of writing separate programs for every operation, the project combines multiple reusable functions into a single user-defined module named `datetext_utils.py`.

The library is accessed through another Python file named `main.py`, demonstrating how Python modules can be imported and reused.

## 2. Problem Identification

Date calculations and text analysis are common operations in many applications.

For example:
- Calculating a person's age from their date of birth.
- Finding the number of days remaining until a birthday.
- Counting vowels in a sentence.
- Checking whether a word is a palindrome.
- Analysing a sentence to calculate word and character statistics.

Writing these operations repeatedly in different programs can lead to duplicated code and make maintenance difficult.

DateText Utils addresses this problem by providing a collection of reusable functions in one Python module.

## 3. Design Approach

The project follows a modular programming approach.

The application is divided into two main Python files:

### A. datetext_utils.py

This file acts as the utility library.

It contains five main functions:

1. `calculate_age()` – Calculates age in completed years.
2. `days_until_next_birthday()` – Calculates the remaining days until the next birthday.
3. `count_vowels()` – Counts vowels in a given text.
4. `is_palindrome()` – Checks whether a word or sentence is a palindrome.
5. `word_statistics()` – Generates statistics about a given sentence.

It also contains a validation function called `validate_date()` to validate and convert date inputs.

### B. main.py

This file acts as the main application.

It imports the functions from `datetext_utils.py` and provides an interactive menu through which users can select and execute different operations.

This separation makes the project easier to understand, maintain and reuse.

## 4. Explanation of Important Design Decisions

### 4.1 Use of the datetime Module

Python's built-in `datetime` module is used for date-related operations.

It provides functionality for:
- Obtaining the current date.
- Representing dates.
- Comparing dates.
- Calculating differences between dates.
- Handling birthdays and leap-year conditions.

Using this module reduces the need to manually perform date calculations.

### 4.2 Use of String Manipulation

String methods are used to process textual data.

Examples include:
- `lower()` to convert text into lowercase.
- `split()` to separate sentences into words.
- `strip()` to remove punctuation around words.
- `isalnum()` to identify letters and numbers.
- `isalpha()` to identify alphabetic characters.

These methods simplify text-processing operations.

### 4.3 Use of Functions

Each utility is implemented as a separate function.

This approach provides:
- Code reusability.
- Better organisation.
- Easier debugging.
- Easier testing.
- Improved readability.

### 4.4 Use of Exception Handling

The project uses exception handling to manage invalid inputs.

Examples include:
- Invalid date formats.
- Future birth dates.
- Non-string inputs for text functions.
- Unsupported input types.

The `try`, `except` and `raise` statements help the program handle errors appropriately instead of producing unexpected results.

### 4.5 Use of the Main Execution Block

The statement:

```python
if __name__ == "__main__":
```

is used in `datetext_utils.py`.

It ensures that the test block executes when the module is run directly.

When the module is imported into another Python file, the test block does not execute automatically.

This is an important feature of reusable Python modules.

## 5. Importing and Reusability

The project demonstrates two different methods of importing Python modules.

**Method 1: Import the complete module**

```python
import datetext_utils

print(datetext_utils.count_vowels("Hello World"))
```

In this method, functions are accessed using the module name followed by a dot.

**Method 2: Import individual functions**

```python
from datetext_utils import count_vowels

print(count_vowels("Hello World"))
```

In this method, individual functions can be accessed directly without writing the module name each time.

Both methods demonstrate how user-defined modules can be reused in different Python programs.

## 6. Special Cases and Boundary Conditions

The project considers several special cases to improve reliability.

### Age Calculator
- Handles birthdays that have not yet occurred in the current year.
- Handles birthdays occurring on the reference date.
- Handles February 29 birthdays in non-leap years.
- Rejects future birth dates.

### Next Birthday Calculator
- Handles birthdays that have already passed.
- Returns zero when the birthday falls on the current date.
- Handles February 29 birthdays by using February 28 in non-leap years.

### Vowel Counter
- Handles uppercase and lowercase vowels.
- Returns zero when no vowels are present.
- Rejects non-string inputs.

### Palindrome Checker
- Ignores spaces.
- Ignores punctuation.
- Ignores uppercase and lowercase differences.
- Returns False for an empty or punctuation-only string.

### Word Statistics
- Handles sentences containing multiple words.
- Handles empty strings.
- Calculates characters including spaces and punctuation.
- Identifies the longest word after removing surrounding punctuation.

## 7. Limitations of the Project

Although DateText Utils performs its intended operations, it has some limitations.

1. The age calculator returns completed years only and does not calculate age in months and days.
2. February 29 birthdays are treated as February 28 in non-leap years.
3. Vowel counting is limited to the five English vowels.
4. Word statistics uses whitespace to identify words.
5. The program currently uses a command-line interface.
6. The project does not currently support multiple languages or advanced linguistic analysis.

## 8. Future Scope and Improvements

The project can be expanded with additional features.

### Date-Related Improvements
- Calculate age in years, months and days.
- Calculate the difference between two dates.
- Add countdowns for important events.
- Support different date formats.

### Text-Related Improvements
- Count individual word frequencies.
- Calculate average word length.
- Identify the most frequently used words.
- Count sentences and paragraphs.
- Support additional languages.

### Application Improvements
- Develop a graphical user interface.
- Add automated unit testing.
- Allow users to save results into files.
- Convert the library into an installable Python package.

## 9. Learning Outcomes

Through this project, the following Python concepts were understood and implemented:

- Creating user-defined Python modules.
- Defining and calling functions.
- Importing complete modules and individual functions.
- Using Python's built-in datetime module.
- Performing string manipulation.
- Using conditional statements and loops.
- Working with dictionaries and lists.
- Implementing exception handling.
- Understanding the `__name__ == "__main__"` condition.
- Designing reusable and modular programs.

## 10. Conclusion

DateText Utils demonstrates the practical application of Python modular programming through a collection of date and text utility functions.

The project successfully brings together date calculations, text processing, input validation and exception handling within a reusable Python module.

By separating the utility library from the main application, the project demonstrates the importance of code organisation, reusability and maintainability.

Overall, this project provides practical experience in Python programming and establishes a foundation for developing larger and more structured software applications.

---

**Project Name:** DateText Utils  
**Case Study:** No. 22  
**Programming Language:** Python 3  
**Development Environment:** Visual Studio Code  
**Project Type:** Python Utility Library