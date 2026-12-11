'''
Given an input string s consisting solely of the characters '(', ')', '{', '}', '[' and ']', determine whether s is a valid string. A string is considered valid if every opening bracket is closed by a matching type of bracket and in the correct order, and every closing bracket has a corresponding opening bracket of the same type.

Example 1:

Inputs:

s = "(){({})}"
Output:

True
'''
s = "(){({})}"

def isValid(s: str) -> bool:
    stack = []
    if s == "":
        return False
    for i in s:
        if i == "[" or i == "{" or i == "(":
            stack.append(i)
        elif i == "]":
            paren = stack.pop()
            if paren == "[":
                continue
        elif i == "}":
            paren = stack.pop()
            if paren == "{":
                continue
            elif i == ")":
                paren = stack.pop()
                if paren == "(":
                        continue
        else:
            return False
    return len(stack) == 0

def isValidCorrect(s: str) -> bool:
    stack = []
    #Create map
    mapping = {")": "(", "}": "{", "]": "["}
    for char in s:
        # if closing key in map
        if char in mapping:
            #if stack is empty or top of stack doesnt equal closing key value return false
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
    return len(stack) == 0
print(isValid(s))