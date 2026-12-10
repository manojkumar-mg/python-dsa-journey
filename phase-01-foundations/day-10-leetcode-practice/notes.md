

\# Day 10 - LeetCode Practice



Date: December 10, 2026

Phase: 01 - Foundations



\## 1. Session Objective



Maintain daily coding consistency and improve

independent problem-solving skills using previously

learned Python fundamentals.



\## 2. Concepts Revised



\- List indexing

\- List traversal

\- Range function

\- Append method

\- String concatenation

\- String comparison

\- Boolean return values

\- Sequential loops

\- Time and space complexity



\## 3. LeetCode 1470 - Shuffle the Array



Difficulty: Easy



\### Problem Statement



Given an array containing 2n elements in the form:



\[x1, x2, ..., xn, y1, y2, ..., yn]



Return the array in the form:



\[x1, y1, x2, y2, ..., xn, yn]



\### Approach



1\. Initialize an empty list x.

2\. Traverse indices from 0 to n-1.

3\. Append nums\[i] to the result.

4\. Append nums\[n+i] to the result.

5\. Return the resulting list.



\### Example



Input: \[2, 5, 1, 3, 4, 7]

n = 3



Iteration 1: \[2, 3]

Iteration 2: \[2, 3, 5, 4]

Iteration 3: \[2, 3, 5, 4, 1, 7]



Output: \[2, 3, 5, 4, 1, 7]



\### Complexity



\- Time Complexity: O(n)

\- Output Space Complexity: O(n)

\- Auxiliary Space Complexity: O(1)



\### Performance



\- Solved independently on the first attempt.

\- Correctly identified the index relationship n+i.

\- No syntax corrections required.

\- No indentation corrections required.

\- Achieved optimal asymptotic time complexity.



\## 4. LeetCode 1662 - Check If Two String Arrays are Equivalent



Difficulty: Easy



\### Problem Statement



Given two arrays of strings, determine whether

they represent the same string after concatenating

all their elements.



\### Initial Approach



Attempted to concatenate adjacent elements using

indices i and i+1 and compare the results.



\### Problem With Initial Approach



\- The two arrays may have different lengths.

\- Accessing i+1 may cause an IndexError.

\- Comparing adjacent elements does not necessarily

&#x20; compare the complete strings.



\### Corrected Approach



1\. Initialize two empty strings x and y.

2\. Traverse word1 and concatenate every element to x.

3\. Traverse word2 and concatenate every element to y.

4\. Return the result of x == y.



\### Example



word1 = \["ab", "c"]

word2 = \["a", "bc"]



Combined word1: "abc"

Combined word2: "abc"



Output: True



\### Complexity



Let N and M represent the total number of characters

in word1 and word2 respectively.



\- Time Complexity: O(N^2 + M^2) worst case.

\- Auxiliary Space Complexity: O(N + M).



Repeated string concatenation may require copying

previously accumulated characters because strings

are immutable.



\### Future Optimization



The join() method can construct the combined

strings more efficiently.



This method will be studied during the upcoming

string methods session.



\### Performance



\- Required guidance to understand the correct approach.

\- Implemented the corrected algorithm independently.

\- No syntax corrections required.

\- No indentation corrections required.



\## 5. Lessons Learned



\- Corresponding elements in two halves of a list

&#x20; can be accessed using i and n+i.

\- Multiple elements can be appended during one iteration.

\- Two lists do not necessarily have the same length.

\- Accessing an invalid index causes an IndexError.

\- String arrays can be combined using separate loops.

\- Boolean expressions can be returned directly.

\- Repeated string concatenation can be inefficient.



\## 6. Daily Performance



| Parameter | Result |

|---|---|

| Problems attempted | 2 |

| Solutions completed | 2 |

| Independent solutions | 1 |

| Guided solutions | 1 |

| Final syntax corrections | 0 |

| Final indentation corrections | 0 |

| Daily coding target | 100% |



\## 7. Improvements



\- Improved list indexing skills.

\- Independently developed an optimal array solution.

\- Improved code formatting and indentation.

\- Correctly implemented string concatenation.

\- Used direct Boolean comparison.



\## 8. Areas for Improvement



\- Understanding all problem constraints before coding.

\- Handling arrays of different lengths.

\- Considering edge cases independently.

\- Developing optimized string algorithms.



\## 9. Cumulative Progress



\- Learning sessions: 10

\- Total LeetCode solutions: 19



\## 10. Upcoming Topics



\- Python string methods

\- upper() and lower()

\- strip() and replace()

\- split() and join()

\- Efficient string construction

\- Two-pointer technique in a later session



Regular theory sessions will resume when ready.



