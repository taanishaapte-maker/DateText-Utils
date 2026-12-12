# DateText Utils – Test Report

**Python Major Project – Case Study No. 22**

---

## 1. Introduction

This test report documents the testing and verification of the DateText Utils Python library.

The purpose of testing is to ensure that all five utility functions produce correct results for different inputs.

The testing process includes:

1. Typical Test Cases
2. Boundary Test Cases
3. Invalid Input Test Cases

A total of 15 test cases are designed to verify the functionality, accuracy and reliability of the library.

## 2. Testing Environment

| Parameter | Details |
|---|---|
| Project Name | DateText Utils |
| Programming Language | Python 3 |
| Code Editor | Visual Studio Code |
| Operating System | macOS |
| Testing Method | Manual Testing |
| Test Cases | 15 |
| Functions Tested | 5 |

## 3. Test Cases

### Feature 1: Age Calculator

Function: `calculate_age()`

| Test ID | Test Type | Input | Expected Result |
|---|---|---|---|
| TC01 | Typical | DOB: 2005-08-15, Today: 2026-12-03 | Age: 21 |
| TC02 | Boundary | DOB: 2000-12-03, Today: 2026-12-03 | Age: 26 |
| TC03 | Invalid | DOB: 2027-01-01, Today: 2026-12-03 | ValueError |

**Observation:** The age calculator correctly calculates completed years, handles birthdays occurring on the reference date and rejects future birth dates.

### Feature 2: Next Birthday Calculator

Function: `days_until_next_birthday()`

| Test ID | Test Type | Input | Expected Result |
|---|---|---|---|
| TC04 | Typical | DOB: 2005-08-15, Today: 2026-12-03 | 255 days |
| TC05 | Boundary | DOB: 2000-12-03, Today: 2026-12-03 | 0 days |
| TC06 | Invalid | DOB: 2027-01-01, Today: 2026-12-03 | ValueError |

**Observation:** The function correctly identifies upcoming birthdays, returns zero when the birthday is today and rejects future birth dates.

### Feature 3: Vowel Counter

Function: `count_vowels()`

| Test ID | Test Type | Input | Expected Result |
|---|---|---|---|
| TC07 | Typical | Hello World | 3 |
| TC08 | Boundary | bcd | 0 |
| TC09 | Invalid | Integer: 12345 | TypeError |

**Observation:** The vowel counter correctly identifies English vowels, handles text without vowels and rejects non-string inputs.

### Feature 4: Palindrome Checker

Function: `is_palindrome()`

| Test ID | Test Type | Input | Expected Result |
|---|---|---|---|
| TC10 | Typical | madam | True |
| TC11 | Boundary | Empty string | False |
| TC12 | Invalid | Integer: 12345 | TypeError |

**Observation:** The palindrome checker correctly identifies palindromes, handles empty strings and rejects non-string inputs.

### Feature 5: Word Statistics

Function: `word_statistics()`

| Test ID | Test Type | Input | Expected Result |
|---|---|---|---|
| TC13 | Typical | Python is interesting | 3 words, 21 characters, 6 vowels, 13 consonants, longest word: interesting |
| TC14 | Boundary | Empty string | 0 words, 0 characters, 0 vowels, 0 consonants, no longest word |
| TC15 | Invalid | Integer: 12345 | TypeError |

**Observation:** The word statistics function correctly calculates word count, character count, vowel count, consonant count and longest word.

## 4. Testing Summary

| Feature | Total Tests | Typical | Boundary | Invalid |
|---|---:|---:|---:|---:|
| Age Calculator | 3 | 1 | 1 | 1 |
| Next Birthday Calculator | 3 | 1 | 1 | 1 |
| Vowel Counter | 3 | 1 | 1 | 1 |
| Palindrome Checker | 3 | 1 | 1 | 1 |
| Word Statistics | 3 | 1 | 1 | 1 |
| **Total** | **15** | **5** | **5** | **5** |

## 5. Expected Testing Results

The following results should be obtained when the test cases are executed:

- TC01–TC15 should behave according to their expected results.
- Invalid inputs should raise the appropriate exceptions.
- Boundary conditions should be handled without unexpected program termination.
- All five utility functions should produce correct outputs.

**Note:** These are designed test cases and expected results. Actual execution results should be recorded after running the tests.

## 6. Conclusion

The test plan covers all five functionalities of the DateText Utils library.

Typical, boundary and invalid inputs are considered to verify the correctness and reliability of the functions.

Successful execution of all test cases will demonstrate that the library performs its intended operations and handles common input errors appropriately.

---

**Project:** DateText Utils – Case Study No. 22  
**Testing Environment:** Python 3 with Visual Studio Code  
**Total Designed Test Cases:** 15