class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if not nums:
            return nums
        zero, i, two = 0,0,len(nums)-1
        while i <= two:
            if nums[i] == 0:
                nums[zero],nums[i] = nums[i], nums[zero]
                zero += 1
                i += 1
            elif nums[i] == 2:
                nums[two],nums[i] = nums[i], nums[two]
                two -= 1
            else:
                i += 1
        return nums