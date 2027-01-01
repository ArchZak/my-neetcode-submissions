class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        given string s of ASCII characters
        return length of longest substring without dupe characters
        substring being a contig seq of characters in the string

        string can be empty 
        string is ASCII characters

        approaches:
        
        left and right pointer:
            we move right pointer up in general case
            if we encounter a duplicate, we move left up untl no more dupe
            store biggest length on ever turn
            going to use a set to keep track
        """

        left, right, answer = 0, 0, 0
        hashset = set()
        while right < len(s):
            while s[right] in hashset:
                hashset.remove(s[left])
                left+=1
            else:
                hashset.add(s[right])
                right+=1
            answer = max(answer, right-left)
            
        return answer