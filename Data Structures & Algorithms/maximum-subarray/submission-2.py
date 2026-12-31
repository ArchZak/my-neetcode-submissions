class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """
        given integer array of numbers (not sorted)
        find subarray with largest sum and return sum

        list will have at least 1 num
        input array isnt sorted
        cant sort obv since then it isnt a subarray

        approaches:
        
        kadanes:
            we will just track the curr sum, if total dips below 0 we start over

        literal:
            tracker = 0, answer = nums[0]
            for num in nums:
                if tracker < 0 then tracker = 0 to start over
                tracker+num and then take max
        """

        tracker, answer = 0, nums[0]
        for num in nums:
            if tracker < 0:
                tracker = 0
            tracker+=num
            answer = max(answer, tracker)
        return answer

