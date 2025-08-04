def expand_center(s, left, right):
    while left >= 0 and right < len(s) and s[left] == s[right]:
        left -= 1
        right += 1
    return s[left+1:right]

def longest_palindrome(s):
    result = ""
    for i in range(len(s)):
        # Odd length palindrome
        temp = expand_center(s, i, i)
        if len(temp) > len(result):
            result = temp
        # Even length palindrome
        temp = expand_center(s, i, i+1)
        if len(temp) > len(result):
            result = temp
    return result

# ---- Input ----
s = input("Enter string: ")
print("Longest Palindromic Substring:", longest_palindrome(s))
