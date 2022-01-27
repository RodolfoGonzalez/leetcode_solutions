class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        total = 0
        romanToNum = {
            'I' : 1,
            'V' : 5,
            'X' : 10,
            'L' : 50,
            'C' : 100,
            'D' : 500,
            'M' : 1000
        }
        stack = []
        
        if(len(s) == 1):
            return romanToNum[s]
        
        for i in range(len(s)):
            if(len(stack) == 0):
                stack.append(s[i])
            elif(len(stack) == 1):
                if(stack[0] == 'I' or stack[0] == 'X' or stack[0] == 'C'):
                    if(romanToNum[s[i]] > romanToNum[stack[0]]):
                        total += (romanToNum[s[i]] - romanToNum[stack[0]])
                        stack.pop()
                    else:
                        total += romanToNum[stack[0]]
                        stack.pop()
                        stack.append(s[i])
                else:
                    total += romanToNum[stack[0]]
                    stack.pop()
                    stack.append(s[i])
        if(len(stack) == 1):
            total += romanToNum[stack[0]]
            
        return total
