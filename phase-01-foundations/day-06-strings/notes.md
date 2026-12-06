

\# Day 6 - Python Strings



Date: December 6, 2026

Phase: 01 - Foundations



\## Learning Objectives



\- Understand string fundamentals.

\- Learn positive and negative indexing.

\- Understand string slicing.

\- Traverse strings using loops.

\- Develop character counting and filtering algorithms.

\- Reverse strings manually.

\- Understand palindrome checking.

\- Solve string-based LeetCode problems.



\## 1. String Fundamentals



A string is an ordered and immutable sequence of characters.



Properties:

\- Ordered

\- Immutable

\- Indexed

\- Iterable

\- Allows duplicate characters

\- Case-sensitive



Example:



&#x20;   s = "Python"



Strings cannot be modified using index assignment.

A new string must be constructed instead.



\## 2. String Indexing



Positive indexing starts from zero.

Negative indexing starts from -1.



&#x20;   s = "PYTHON"

&#x20;   s\[0]    # P

&#x20;   s\[-1]   # N



Last valid positive index = len(s) - 1



\## 3. String Operations



\- Concatenation: +

\- Repetition: \*

\- Membership: in, not in

\- Comparison: ==, !=

\- Length: len()



Strings are case-sensitive.



&#x20;   "data" in "Data Science"  # False



\## 4. String Slicing



Syntax:



&#x20;   string\[start:stop:step]



\- Start index is included.

\- Stop index is excluded.

\- Default step is 1.

\- Negative step traverses backwards.

\- Step cannot be zero.



Examples:



&#x20;   s = "PYTHON"

&#x20;   s\[0:3]    # PYT

&#x20;   s\[::2]    # PTO

&#x20;   s\[::-1]   # NOHTYP



Extracting k characters generally requires

O(k) time and O(k) result space.



\## 5. String Traversal



Direct traversal:



&#x20;   for i in s:

&#x20;       print(i)



Index-based traversal:



&#x20;   for i in range(len(s)):

&#x20;       print(i, s\[i])



While loop traversal:



&#x20;   i = 0

&#x20;   while i < len(s):

&#x20;       print(s\[i])

&#x20;       i += 1



\## 6. Character Counting



Initialize a counter before the loop.

Check each character using a condition.

Increment the counter when the condition is true.



Time Complexity: O(n)

Auxiliary Space Complexity: O(1)



\## 7. String Filtering



Initialize an empty string.

Traverse the original string.

Add characters that satisfy the condition.



Repeated string concatenation can take

O(n^2) time in the worst case.



\## 8. String Reversal



Using a for loop:



&#x20;   new = ""

&#x20;   for i in range(len(s)-1, -1, -1):

&#x20;       new = new + s\[i]



Using a while loop:



&#x20;   new = ""

&#x20;   i = len(s) - 1

&#x20;   while i >= 0:

&#x20;       new = new + s\[i]

&#x20;       i -= 1



\## 9. Palindrome Checking



A palindrome reads the same forwards and backwards.



Examples:

\- madam

\- level

\- racecar



Reverse the string and compare it with the original.



&#x20;   print(new == s)



\## 10. Character Frequency and Positions



Use index-based traversal to identify matching characters.

Increment the counter and append matching indexes to a list.



Time Complexity: O(n)

Result Space Complexity: O(k), where k is the number of matches.



\## Practice Problems Completed



1\. Count vowels.

2\. Count vowels and consonants.

3\. Remove vowels.

4\. Reverse a string manually.

5\. Palindrome checking.

6\. Character frequency and positions.



Independent solutions: 5/6

Guided solutions: 1/6



\## Revision Completed



\- Nested loop output prediction.

\- Second largest distinct element.

\- Sum of digits of every number in a list.



\## LeetCode Problems



\### 1108 - Defanging an IP Address



Approach:

Traverse each character.

Replace dots with "\[.]".

Preserve all other characters.



Time: O(n^2) worst case

Space: O(n)



Implemented after detailed problem explanation.



\### 2011 - Final Value of Variable After Performing Operations



Approach:

Initialize x to zero.

Traverse the operations list.

Increment or decrement based on string comparison.



Time: O(n)

Auxiliary Space: O(1)



Solved independently.



Alternative approaches:

\- Logical OR operator.

\- Membership operator.

\- Checking the middle character.



\## Mistakes and Lessons



1\. String comparison is case-sensitive.

2\. Do not compare an integer with a range object.

3\. Backward while loop condition should be i >= 0.

4\. Keep append operations outside inner loops when necessary.

5\. Understand the problem statement before writing code.

6\. Return the final result outside the loop.



\## Performance



\- String fundamentals assessment: 9/10

\- String slicing assessment: 9/10

\- Total theory assessment: 18/20

\- Practice problems: 6/6

\- LeetCode solutions: 2/2

\- Overall independent coding: 6/8

\- Total LeetCode solutions since Day 1: 11



\## Topics Postponed



Advanced string methods and efficient string construction

will be covered in an upcoming session.



\## Learning Outcome



Improved ability to apply loops, conditional statements,

indexing, membership operators and lists to string problems.



