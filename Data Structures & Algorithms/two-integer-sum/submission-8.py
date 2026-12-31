class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        inputs:
            array of integers, at least 2 nums
            target num to add up to

        outputs:
            pick i and j where i != j that up to target

        at least 2 nums
        answer is guaranteed
        only 1 valid answer

        approach:
            use a dict to make key the complement we need and i the index of earlier
            {4:0}
        """

        hashdict = {}
        for i, v in enumerate(nums):
            diff = target-v
            if target-diff in hashdict:
                return [hashdict[target-diff], i]
            hashdict[diff] = i