"""
3. Longest Substring Without Repeating Characters
Solved
Medium
Topics
premium lock icon
Companies
Hint
Given a string s, find the length of the longest substring without duplicate characters.

 

Example 1:

Input: s = "abcabcbb"

Output: 3
Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.
Example 2:

Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
Example 3:

Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
 

Constraints:

0 <= s.length <= 5 * 104
s consists of English letters, digits, symbols and spaces."""


def lengthOfLongestSubstring(self, s: str) -> int:
    answers = []
    oldPos = 0
    for i, c in enumerate(s):
        # print('--', i, s[i], s[oldPos:i], s, s.find(s[i], oldPos) )
        if s[i] in s[oldPos:i]:
            answers.append(s[oldPos:i])
            # print('===', s[oldPos:i], oldPos)
            oldPos = s.find(s[i], oldPos) + 1
            # print("new oldpos", oldPos)
            
            
    answers.append(s[oldPos:])        
    # print('answer', answers)
    # print( max([len(x) for x in answers]) if answers else len(s) )
    return max([len(x) for x in answers]) if answers else len(s)


if __name__  == "__main__":
    # print(lengthOfLongestSubstring(None, "abcabcbb"))
    # print(lengthOfLongestSubstring(None, "bbbbb"))
    # print(lengthOfLongestSubstring(None, "pwwkew"))
    print(lengthOfLongestSubstring(None, " "))