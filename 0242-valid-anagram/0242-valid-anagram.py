class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s)!=len(t):
            return False
        
        character={}
        for i in range(0,len(s)):
            character[s[i]]=character.get(s[i],0)+1
        for i in range(0,len(t)):
                character[t[i]]=character.get(t[i],0)-1
        if all(value == 0 for value in character.values()):
            return True 
        else:
            return False