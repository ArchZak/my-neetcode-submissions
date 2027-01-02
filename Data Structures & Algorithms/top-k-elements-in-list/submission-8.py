class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        given an int array of nums and a target k
        return list of k most freq elms in array (in any order)

        input can be unsorted
        answer is unique and an answer exists (so k is less than # of unique nums)
        will have at least 1 num in array

        approaches:
            going to loop through list and use dict to count occur of each num
            then going to loop through dict to have list of nums where they belong
            so an index is how many times it occured
            then loop backwards and then just return when done
        """

        hashdict = {} #stores num:counter
        for num in nums:
            hashdict[num] = hashdict.get(num,0)+1

        tracker = [[] for _ in range(len(nums)+1)] #stores counter:[num,num,...]
        for key, val in hashdict.items():
            tracker[val].append(key)
        
        answer = []
        for i in range(len(tracker)-1, -1, -1):
            if len(answer) < k:
                answer+=tracker[i]
            else:
                break
        
        return answer
        
        