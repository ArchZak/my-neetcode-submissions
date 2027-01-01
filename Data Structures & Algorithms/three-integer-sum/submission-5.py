class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        given int array nums and target auto is 0
        return all triplet vals where they add up to target in a list

        return vals in the array so [[1,2,3]]
        i j k need to be distinct
        dont want duplicate outputs in return, but can be any order
        triplet not guaranteed
        at least 3 nums in array
        input isnt sorted so we need to sort it

        approaches:
            two pointer + for loop
            use for loop to pick a number, then do two pointers to get triplets
        """

        answer = set()
        nums.sort()
        for i, val in enumerate(nums):
            left, right = 0, len(nums)-1
            while left < right:
                temp = nums[left]+nums[i]+nums[right]
                if temp < 0 or left == i:
                    left+=1
                elif temp > 0 or right == i:
                    right-=1
                else:
                    triplet = sorted([nums[left],nums[i],nums[right]])
                    answer.add(tuple(triplet))
                    left+=1
                    right-=1
        
        return [list(x) for x in answer]
