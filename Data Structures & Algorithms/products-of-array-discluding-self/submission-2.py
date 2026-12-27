class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        left_nums = []
        right_nums = []

        cur_left = 1
        for i in range(len(nums)):
            left_nums.append(cur_left)
            cur_left *= nums[i]


        cur_right = 1
        for i in range(len(nums)-1, -1, -1):
            right_nums.append(cur_right)
            cur_right *= nums[i]

        right_nums.reverse()

        res = []

        for i in range(len(nums)):
            res.append(left_nums[i] * right_nums[i])

        return res