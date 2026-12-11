class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_counter = 0
        seen = set()
        if len(s) >= 2 :
            left = 0
            right = 1
            seen.add(s[left])
            while right < len(s):
                if s[right] not in seen:
                    counter = right - left + 1
                    seen.add(s[right])
                    max_counter = max(counter, max_counter)
                    right += 1
                elif s[right] in seen:
                    seen.remove(s[left])
                    left += 1
        else:
            return len(s)
        return max_counter                