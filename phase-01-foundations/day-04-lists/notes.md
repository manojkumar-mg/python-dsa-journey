\# Day 4 - Python Lists and Array Fundamentals



Date: 04 December 2026

Phase: 01 - Foundations



\## Topics Covered



\- Python list fundamentals

\- Positive and negative indexing

\- Direct list traversal

\- Index-based traversal

\- List methods

\- Filtering list elements

\- Sum and average

\- Maximum and minimum

\- Linear search

\- Counting occurrences

\- Positive and negative infinity

\- Second largest distinct element

\- Reversing a list

\- Running sum

\- Counting digits using nested loops



\## Important List Methods



| Method | Purpose |

|--------|---------|

| append() | Add an element at the end |

| insert() | Insert an element at an index |

| remove() | Remove the first matching value |

| pop() | Remove and return an element |

| count() | Count occurrences |

| index() | Find the first matching index |

| sort() | Sort the list in place |

| reverse() | Reverse the list in place |

| extend() | Add multiple elements |



\## Direct List Traversal



Use direct traversal when only the element value is needed.



&#x20;   for i in nums:

&#x20;       print(i)



\## Index-Based Traversal



Use index-based traversal when the position of an element is needed.



&#x20;   for i in range(len(nums)):

&#x20;       print(i, nums\[i])



\## Maximum and Minimum



Initialize tracking variables with the first element

instead of zero to handle negative numbers correctly.



&#x20;   x = nums\[0]

&#x20;   y = nums\[0]



&#x20;   for i in nums:

&#x20;       if i > x:

&#x20;           x = i

&#x20;       if i < y:

&#x20;           y = i



Time Complexity: O(n)

Space Complexity: O(1)



\## Linear Search



\- Initialize result with -1.

\- Compare each element with the target.

\- Store the index when the target is found.

\- Use break to stop unnecessary iterations.

\- Return or print the result.



Best Case: O(1)

Worst Case: O(n)

Space Complexity: O(1)



\## Positive and Negative Infinity



&#x20;   float('inf')

&#x20;   float('-inf')



Positive infinity is greater than every finite number.

Negative infinity is smaller than every finite number.



Negative infinity can be used to initialize a maximum

tracking variable.



\## Second Largest Distinct Element



Approach:

1\. Find the largest element.

2\. Traverse the list again.

3\. Find the largest element strictly smaller than the maximum.



Time Complexity: O(n)

Space Complexity: O(1)



Assumption: At least two distinct numbers exist.



\## Reverse a List



Traverse the list from the last index to the first index.



&#x20;   new = \[]



&#x20;   for i in range(len(nums) - 1, -1, -1):

&#x20;       new.append(nums\[i])



Time Complexity: O(n)

Space Complexity: O(n)



\## LeetCode Problems



\### 1480 - Running Sum of 1d Array



Approach:

\- Initialize an accumulator.

\- Add each element to the accumulator.

\- Append the running total to a new list.

\- Return the new list.



Time Complexity: O(n)

Space Complexity: O(n)



Performance: Independent algorithm with minor

initialization and indentation corrections.



\### 1295 - Find Numbers with Even Number of Digits



Approach:

\- Traverse the list.

\- Reset the digit counter for every number.

\- Count digits using integer division.

\- Check whether the digit count is even.

\- Return the total count.



Time Complexity: O(n \* d)

Space Complexity: O(1)



Performance: Independent algorithm with one logical

correction involving integer division.



\## Mistakes and Corrections



1\. Confused list indices with element values.

2\. Used incorrect indentation in conditional statements.

3\. Printed the search index without updating result.

4\. Used sum as a variable name, shadowing a built-in.

5\. Initially misunderstood chained comparisons.

6\. Confused second largest with second largest distinct.

7\. Forgot to initialize the output list in LeetCode 1480.

8\. Incorrectly indented the return statement.

9\. Divided the digit counter instead of the original number.

10\. Forgot to assign the result of integer division.



\## Learning Outcomes



\- Improved independent problem-solving.

\- Understood list traversal and manipulation.

\- Implemented basic searching algorithms.

\- Combined loops, conditions and list operations.

\- Learned to handle negative numbers and duplicates.

\- Completed 13 practice exercises.

\- Developed solutions for two LeetCode problems.



\## Areas for Improvement



\- Indentation accuracy

\- Variable initialization

\- Updating variables correctly

\- Edge case analysis

\- Developing unfamiliar algorithms independently



\## Status



Learning and practice completed.

LeetCode submission acceptance not yet verified.

