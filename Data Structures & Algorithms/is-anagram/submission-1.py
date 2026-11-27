class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s)!=len(t)):
            return False
        s_stor=sorted(s)
        t_stor=sorted(t)

        for i in range(len(s)):
            if( s_stor[i] != t_stor[i] ):
                return False

        return True
    

        