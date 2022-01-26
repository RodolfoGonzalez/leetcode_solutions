class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []
        i = 0
        if(len(s) == 1 or len(s) == 0):
            return False
        while i < len(s):
            if(s[i] == "(" or s[i] == "{" or s[i] == "["):
                stack.append(s[i])
            else:
                if(len(stack) == 0):
                    return False
                elif(s[i] == ")" and stack[-1] == "("):
                    stack.pop()
                elif(s[i] == "}" and stack[-1] == "{"):
                    stack.pop()
                elif(s[i] == "]" and stack[-1] == "["):
                    stack.pop()
                else:
                    return False
            i += 1
        if(len(stack) != 0):
            return False
        return True
