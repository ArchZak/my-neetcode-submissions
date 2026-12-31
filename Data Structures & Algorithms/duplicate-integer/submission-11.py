class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        given array of ints
        return true if dupes, false if none

        can have empty list
        ints can be positive or negative
        not sorted
        array can be out of bounds

        appraoches:

        indexing:
            set number we find to -1
            if we check an index and it's -1, then true
            if we process whole thing then false
        """

        return len(set(nums)) != len(nums)
            