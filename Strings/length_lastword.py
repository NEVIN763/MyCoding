class Solution:
    def lengthOfLastWord(Self,s):
        words=s.split()
        return len(words[-1])  
