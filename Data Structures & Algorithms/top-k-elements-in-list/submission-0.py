class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_dict = {}
        for i in range(len(nums)):
            if nums[i] in num_dict:
                num_dict[nums[i]] += 1
            else:
                num_dict[nums[i]] = 1
        ans_list =[]
        for i in range(len(nums)):
            ans_list.append([])
        for i in num_dict:
            ans_list[num_dict[i] - 1].append(i)
        ans = []
        i = len(ans_list) - 1
        while k > 0:
            if len(ans_list[i]) == 0:
                i -= 1
            else:
                ans += ans_list[i]
                k -= len(ans_list[i])
                i -= 1
        return ans
