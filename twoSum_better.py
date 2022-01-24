class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        holder = dict()
        for i in range(len(nums)):
            if(target-nums[i] in holder):
                return(holder[target-nums[i]], i)
            holder[nums[i]] = i
        return []
