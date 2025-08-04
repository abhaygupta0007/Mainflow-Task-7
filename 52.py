def generate_parentheses(n):
    result = []
    
    def backtrack(s, open_count, close_count):
        if len(s) == 2 * n:
            result.append(s)
            return
        if open_count < n:
            backtrack(s + "(", open_count + 1, close_count)
        if close_count < open_count:
            backtrack(s + ")", open_count, close_count + 1)

    backtrack("", 0, 0)
    return result

# ---- Input ----
n = int(input("Enter number of pairs: "))
print("All Valid Parentheses Combinations:")
for combo in generate_parentheses(n):
    print(combo)
