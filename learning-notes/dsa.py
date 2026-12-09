def valid_parantheses(s):
    if len(s) % 2 != 0 :
            return False
    pairs = {"}" : "{" , ")" : "(", "]" : "["}
    stack = []

    for char in s:
        if char in "{[(" :
            stack.append(char)
        elif char in "}])" :
            if stack.pop() != pairs[char] and not stack :
                return False
    return len(stack) == 0

          
          
