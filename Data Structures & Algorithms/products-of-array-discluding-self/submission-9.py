class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        given array of integers
        return array where index is product of all eleents except its own index

        input will have at least 2 elements
        number wont overflow
        an index can be 0, pos up to 30, neg up to -30

        approach:
            prefix suffix approach
            so we will roll forward and multiply array using prefix*curr
            then we roll backwards and multiply array by suffix*curr

        literal:
            1 [1,2,4,6] 1
            [1,1,2,8]
            [48,24,12,8]
        """
        output = [1]*len(nums)
        prefix = nums[0]
        for i in range(1, len(nums)):
            output[i] = prefix
            prefix*=nums[i]
        
        suffix = nums[-1]
        for i in range(len(nums)-2,-1,-1):
            output[i] *= suffix
            suffix*=nums[i]
        
        return output
            
