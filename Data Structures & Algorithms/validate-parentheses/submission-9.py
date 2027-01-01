class Solution:
    def isValid(self, s: str) -> bool:
        """
        given sting s made up of paranthesis symbols
        if string s is valid return true, false otw

        valid being:
        1) every open bracket as the same type of close
        2) open brackets are closed in correct order
        3) every close has a corresponding open

        string will have at least 1 character
        will only be paranthesis
        just return true or false

        approaches:
            stack to track paranthesis
            push to stack if open
            pop from stack if close and match
            if match fails then false 
            if stack is empty and we exit loop, return true
        """
        stack = []
        for p in s:
            if p in ("(", "{", "["):
                stack.append(p)
            else:
                if stack:
                    curr = stack.pop()
                    if (p == ")" and curr != "(") or (p == "}" and curr != "{") or (p == "]" and curr != "["):
                     return False   
                else:
                    return False

        return not stack