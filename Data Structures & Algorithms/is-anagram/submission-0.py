class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s=list(map(str,s))
        t=list(map(str,t))
        empty_dict_s={}
        empty_dict_t={}
        if len(s)==len(t):
            if set(s)==set(t):
                for i in set(s):
                    empty_dict_s[i]=0
                    empty_dict_t[i]=0
                for i in range(len(s)):
                    empty_dict_s[s[i]]+=1
                    empty_dict_t[t[i]]+=1
                if empty_dict_s==empty_dict_t:
                    return True
                else:
                    return False
            else:
                return False
        else:
            return False   

