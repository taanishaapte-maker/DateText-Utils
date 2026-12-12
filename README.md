# DateText Utils – Date and Text Utility Library

**Python Major Project – Case Study No. 22**

---

## 1. Project Overview

DateText Utils is a reusable Python utility library developed to perform date-related calculations and text-processing operations.

The project combines Python's built-in `datetime` module with user-defined functions to provide commonly used utilities such as age calculation, next birthday calculation, vowel counting, palindrome checking and word statistics.

The main objective of this project is to understand Python modules, functions, imports, exception handling and code reusability.

## 2. Project Objectives

- Create a reusable user-defined Python module.
- Perform date calculations using the `datetime` module.
- Handle birthdays and leap-year conditions.
- Develop text-processing functions.
- Demonstrate both Python import styles.
- Understand the use of `if __name__ == "__main__":`.
- Implement input validation and exception handling.

## 3. Features and Functionalities

### A. Age Calculator
Calculates a person's age in completed years using their date of birth.

### B. Next Birthday Calculator
Calculates the number of days remaining until the next birthday. It also handles birthdays that have already passed and February 29 birthdays.

### C. Vowel Counter
Counts the total number of vowels (a, e, i, o, u) present in a given word or sentence.

### D. Palindrome Checker
Checks whether a word or sentence reads the same forward and backward. It ignores spaces, punctuation and uppercase/lowercase differences.

### E. Word Statistics
Analyses a sentence and displays:
- Total number of words.
- Total number of characters.
- Total number of vowels.
- Total number of consonants.
- Longest word.

## 4. Technologies Used

- **Programming Language:** Python 3
- **Code Editor:** Visual Studio Code
- **Built-in Modules:** datetime, string
- **Concepts:** Functions, modules, imports, conditional statements, loops, dictionaries, exception handling and string manipulation.

No external Python packages are required.

## 5. Project Folder Structure

```text
DateText_Utils_Project/
│
├── datetext_utils.py
│
├── main.py
│
├── README.md
│
├── test_report.md
│
└── analytical_note.md
```

### File Descriptions

- `datetext_utils.py`: Contains all five reusable utility functions and a main test block.
- `main.py`: Imports the utility module and provides an interactive menu to access its functionalities.
- `README.md`: Contains project information and execution instructions.
- `test_report.md`: Documents test cases and their expected results.
- `analytical_note.md`: Explains design decisions, limitations and possible improvements.

## 6. Python Concepts Implemented

### A. User-Defined Modules
The `datetext_utils.py` file acts as a reusable Python module containing all the utility functions.

### B. Import Statements

The project demonstrates two import methods.

**Method 1: Import the complete module**

```python
import datetext_utils

print(datetext_utils.count_vowels("Hello World"))
```

**Method 2: Import individual functions**

```python
from datetext_utils import count_vowels

print(count_vowels("Hello World"))
```

### C. Main Execution Block

The following statement ensures that the test block executes only when the module is run directly.

```python
if __name__ == "__main__":
    print("DateText Utils Library")
```

When the module is imported into another Python file, this block does not execute.

### D. Datetime Module

The built-in `datetime` module is used to obtain the current date and perform age and birthday calculations.

### E. Exception Handling

The project uses `try`, `except` and `raise` to handle invalid inputs and prevent unexpected program termination.

## 7. Installation and Execution

### Requirements

1. Python 3 installed on the computer.
2. Visual Studio Code installed.
3. Python extension installed in VS Code.

### Step 1: Open the Project

Open the `DateText_Utils_Project` folder in Visual Studio Code.

### Step 2: Open the Terminal

Select:

**Terminal → New Terminal**

### Step 3: Run the Utility Module Directly

Execute:

```bash
python3 datetext_utils.py
```

This runs the test block inside the utility module.

### Step 4: Run the Main Program

Execute:

```bash
python3 main.py
```

This opens the interactive menu through which users can access all five functionalities.

## 8. Sample Inputs and Outputs

| Feature | Sample Input | Expected Output |
|---|---|---|
| Age Calculator | 2005-08-15 | 21 years (on 2026-12-03) |
| Next Birthday | 2005-08-15 | 255 days (on 2026-12-03) |
| Vowel Counter | Hello World | 3 vowels |
| Palindrome Checker | Madam | True |
| Word Statistics | Python is interesting | 3 words |

## 9. Testing and Verification

The project is tested using different categories of inputs:

- **Typical Inputs:** Normal valid words, sentences and dates.
- **Boundary Inputs:** Empty strings, birthdays occurring today and leap-year dates.
- **Invalid Inputs:** Incorrect date formats, future birth dates and unsupported data types.

The results are checked against expected outputs to verify the correctness of each function.

Detailed test cases and results are provided in `test_report.md`.

## 10. Limitations

- The age calculator returns age in completed years only.
- February 29 birthdays are treated as February 28 in non-leap years.
- Vowel counting considers the five English vowels only.
- The palindrome checker does not consider spaces or punctuation.
- Word statistics uses whitespace to identify words.
- The program currently operates through a command-line interface.

## 11. Future Improvements

The project can be improved by:

- Adding a graphical user interface.
- Supporting additional languages and vowel systems.
- Providing more detailed date calculations.
- Adding file-based input and output.
- Supporting additional text-analysis functionalities.
- Creating automated unit tests.

## 12. Conclusion

DateText Utils demonstrates how Python modules can be created and reused to organise code efficiently.

Through this project, concepts such as user-defined modules, import statements, the datetime module, string manipulation, exception handling and the main execution block are implemented practically.

The project provides a simple and reusable solution for common date and text operations while improving understanding of modular programming in Python.

---

**Project:** DateText Utils – Case Study No. 22  
**Language:** Python 3  
**Development Environment:** Visual Studio Code