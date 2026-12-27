
def isBalanced(expres):
    stack = []
    for char in expres:
        if char in ["[","(","{"]:
            stack.append(char)
        else:
            if not stack:
                return false
            current_char = stack.pop()
            if current_char == "(":
                if char != ")":
                    return False
            if current_char == "[":
                if char != "]":
                    return False
            if current_char == "{":
                if char != "}":
                    return False
    if stack:
        return False
    return True
            

expres = "[({})]"

if(isBalanced(expres)):
    print("balanced")
else:
    print("Not balanced")