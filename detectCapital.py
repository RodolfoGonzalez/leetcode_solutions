class Solution(object):
    def detectCapitalUse(self, word):
        """
        :type word: str
        :rtype: bool
        """
        count = 0
        for i in range(len(word)):
            if(word[i].isupper()):
                count+=1
        return (len(word) == count or count==0 or (count==1 and word[0].isupper()))
        
