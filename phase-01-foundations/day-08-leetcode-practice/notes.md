

\# Day 8 - LeetCode Practice



Date: December 8, 2026

Phase: 01 - Foundations



\## 1. Session Objective



Maintain coding consistency during semester examinations

by solving two LeetCode problems using previously learned

Python concepts.



No new theory was introduced.



\## 2. Concepts Revised



\- List traversal

\- String traversal

\- Nested loops

\- Counter variables

\- Variable initialization

\- Running sum

\- Maximum value tracking

\- Conditional statements

\- Indentation



\## 3. LeetCode 2114 - Maximum Number of Words Found in Sentences



Difficulty: Easy



\### Problem



Find the maximum number of words present in any sentence

from a given list of sentences.



\### Key Observation



Number of words = Number of spaces + 1



\### Approach



1\. Initialize highest to zero.

2\. Traverse each sentence using the outer loop.

3\. Initialize count to one for every sentence.

4\. Traverse each character using the inner loop.

5\. Increment count whenever a space is encountered.

6\. Compare count with highest after the inner loop.

7\. Update highest when count is greater.

8\. Return highest.



\### Complexity



\- Time: O(n), where n is the total number of characters.

\- Auxiliary Space: O(1).



\### Mistakes



\- Initially initialized count outside the outer loop.

\- Initially returned the accumulated count instead of

&#x20; the maximum word count.

\- Inconsistent indentation.

\- Compared the maximum after every character instead

&#x20; of after completing each sentence.



\### Lessons Learned



Reset temporary counters for each outer-loop iteration.



Compare the final word count after processing the

entire sentence.



\### Performance



\- Guided solution.

\- Corrected the core logic after receiving hints.



\## 4. LeetCode 1732 - Find the Highest Altitude



Difficulty: Easy



\### Problem



Find the highest altitude reached by a biker starting

at altitude zero, given a list of altitude changes.



\### Key Observation



New altitude = Current altitude + Gain



\### Approach



1\. Initialize total and highest to zero.

2\. Traverse the gain list.

3\. Add each gain to total.

4\. Compare total with highest.

5\. Update highest when total is greater.

6\. Return highest.



\### Example



Input: \[-5, 1, 5, 0, -7]



Actual altitudes: \[0, -5, -4, 1, 1, -6]



Output: 1



\### Complexity



\- Time: O(n).

\- Auxiliary Space: O(1).



\### Mistakes



\- Inconsistent indentation.



\### Lessons Learned



The highest altitude is not necessarily the largest

element in the gain list.



The starting altitude must also be considered.



Running sum and maximum tracking can be combined

without creating an additional list.



\### Performance



\- Required detailed problem explanation.

\- Correct implementation logic after guidance.

\- Only indentation correction was required.



\## 5. Daily Performance



| Parameter | Result |

|---|---|

| Problems attempted | 2 |

| Solutions completed | 2 |

| Independent solutions | 0 |

| Guided solutions | 2 |

| New theory | None |

| Daily coding target | 100% |



\## 6. Areas for Improvement



\- Understanding problem statements independently.

\- Combining previously learned concepts.

\- Correct placement of variable initialization.

\- Maintaining consistent four-space indentation.

\- Identifying the correct return value.



\## 7. Cumulative Progress



\- Learning sessions: 8

\- Total LeetCode solutions: 15



\## 8. Academic Priority



Continue solving two LeetCode problems daily during

semester examinations.



Resume regular DSA learning when ready.



\## 9. Upcoming Topics



\- Python string methods

\- Case conversion

\- Strip, split and join

\- Replace

\- Efficient string construction



