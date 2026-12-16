class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic1 = {}
        ans = []
        for i in range(len(nums)):
            if nums[i] in dic1:
                dic1[nums[i]] +=1
            else:
                dic1[nums[i]] = 1
        dic1 = sorted(dic1, key=dic1.get, reverse=True)
        for i in range(k):
            ans.append(dic1[i])
        return ans