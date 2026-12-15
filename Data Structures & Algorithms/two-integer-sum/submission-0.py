class Solution:
    def twoSum(self, nums: List[int], tar: int) -> List[int]:
        dic1 = {}
        compl = 0
        for i in range(len(nums)):
            compl = tar - nums[i]
            if compl not in dic1:
                dic1[nums[i]] = i
            else:
                return[dic1[compl],i]
        