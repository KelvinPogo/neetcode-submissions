class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # was thinking aloud and figured it out
        # the product without element i is just the 
        # whole product // i
        # but how can we optimize further? 
        # so using a hashmap would make it o(1)
        # welp this doesnt work stupid 0 
        # solution is to multiply left prod and right prod
        # of the index 

        res = [1] * len(nums)

        left = 1
        for i in range(len(nums)):
            res[i] = left
            left = nums[i] * left      
        right = 1
        for i in range(len(nums) - 1, -1, -1): # [1, 1, 2, 8]
            res[i] = res[i] * right
            right = nums[i] * right
        return res
        




        


        


        