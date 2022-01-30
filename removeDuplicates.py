class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        counter = 0
        for i in range(len(nums)):
            if(i == 0):
                counter += 1
                continue
            else:
                if nums[i] == nums[i-1]:
                    continue
                else:
                    nums[counter] = nums[i]
                    counter += 1
                    continue

        return counter
