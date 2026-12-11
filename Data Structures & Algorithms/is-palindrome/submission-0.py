class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        alphanumerical_string=""
        alphanumerics=set('1234567890qwertyuiopasdfghjklzxcvbnm')
        for i in range(len(s)):
            if s[i] in alphanumerics:
                alphanumerical_string+=s[i]
        left=0
        right=len(alphanumerical_string)-1
        ans=True
        while left<right:
            if alphanumerical_string[left]!=alphanumerical_string[right]:
                ans=False
                break
            elif alphanumerical_string[left]==alphanumerical_string[right]:
                left+=1
                right-=1
        return ans


