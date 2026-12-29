# 1. Anagram

# Given two strings, determine whether they are anagrams of each other. Two strings are anagrams if they contain the same characters with the same frequencies, regardless of their order.
# Print True if the strings are anagrams; otherwise, print False.

# Example 1:
# Sample Input: a = "ABCD", b = "DABC"
# Sample Output: True

# Explanation:
# Anagrams are strings with the same character content, and the characters' frequency (or number) are also the same.

a=input()
b=input()
sorted_a=sorted(a)
sorted_b=sorted(b)
if sorted_a == sorted_b:
    print(True)
else:
    print(False)