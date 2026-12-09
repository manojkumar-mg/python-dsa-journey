

\# Day 9 - LeetCode Practice



Date: December 9, 2026

Phase: 01 - Foundations



\## 1. Session Objective



Maintain daily coding consistency by solving two

LeetCode problems and revising Python fundamentals.



\## 2. Concepts Revised



\- List traversal

\- Counter variables

\- Maximum value tracking

\- Conditional statements

\- Resetting counters

\- List indexing

\- List methods

\- In-place list modification

\- Time and space complexity



\## 3. LeetCode 485 - Max Consecutive Ones



Difficulty: Easy



\### Problem



Find the maximum number of consecutive ones

in a binary list.



\### Approach



1\. Initialize x and y to zero.

2\. Traverse every element in the list.

3\. Increment x whenever the element is one.

4\. Reset x to zero whenever the element is zero.

5\. Compare x with y and update y when x is greater.

6\. Return y.



\### Variables



\- x: Current consecutive count.

\- y: Maximum consecutive count.



\### Example



Input: \[1, 1, 0, 1, 1, 1]

Output: 3



\### Complexity



\- Time: O(n).

\- Auxiliary Space: O(1).



\### Performance



\- Developed the complete algorithm independently.

\- Required only indentation correction.

\- Improved in combining counting, resetting

&#x20; and maximum tracking.



\## 4. LeetCode 283 - Move Zeroes



Difficulty: Easy



\### Problem



Move all zeroes to the end of a list while preserving

the relative order of non-zero elements.



Modify the original list without creating another list.



\### Initial Approach



Remove zeroes and append them to the end.



\### Initial Mistakes



\- Attempted to use pop() on an integer.

\- Attempted to remove elements while traversing

&#x20; the same list.



\### Corrected Basic Approach



1\. Count the number of zeroes.

2\. Remove the first zero and append it to the end.

3\. Repeat the operation for the number of zeroes.



Time Complexity: O(n^2) worst case.

Auxiliary Space Complexity: O(1).



\### Optimized Approach



1\. Initialize an index variable x to zero.

2\. Traverse every element in nums.

3\. If the element is non-zero, assign it to nums\[x].

4\. Increment x after each non-zero assignment.

5\. Fill all remaining positions with zeroes.



\### Example



Input: \[0, 1, 0, 3, 12]



After moving non-zero elements:

\[1, 3, 12, 3, 12]



After filling remaining positions:

\[1, 3, 12, 0, 0]



\### Complexity



\- Time: O(n).

\- Auxiliary Space: O(1).



Two sequential loops have linear time complexity.



O(n) + O(n) = O(n)



\### Performance



\- Initial removal and append idea developed independently.

\- Optimized algorithm provided through guidance.

\- Introduced an index-based technique related to

&#x20; two pointers.



\## 5. Lessons Learned



\- Reset counters when a consecutive sequence ends.

\- Preserve the maximum value separately.

\- List methods must be applied to list objects.

\- Avoid removing elements while traversing the same list.

\- In-place modification does not require a new list.

\- Sequential loops are different from nested loops.

\- A function that modifies a list in place may not

&#x20; require a return statement.



\## 6. Daily Performance



| Parameter | Result |

|---|---|

| Problems attempted | 2 |

| Solutions completed | 2 |

| Independent solutions | 1 |

| Guided solutions | 1 |

| Daily coding target | 100% |



\## 7. Areas for Improvement



\- Consistent four-space indentation.

\- Understanding in-place operations.

\- Correct usage of list methods.

\- Developing optimized solutions independently.



\## 8. Cumulative Progress



\- Learning sessions: 9

\- Total LeetCode solutions: 17



\## 9. Upcoming Topics



\- Python string methods

\- Case conversion

\- Strip, split and join

\- Replace

\- Efficient string construction

\- Two-pointer technique in a later session



Resume regular theory sessions when ready.



