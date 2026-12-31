class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        given two strings s and t
        return true if anagrams and false if not

        anagrams being that they same # of chars and same chars, order doesnt matter

        strings are only lowercase english
        strings can be diff len
        string wont be empty

        approaches:
            going to use a dict to tracker letter and num
            after removing all of them, if any arent 0 return false
        """

        hashdict = {}
        for letter in s:
            hashdict[letter] = hashdict.get(letter,0)+1
        for letter in t:
            hashdict[letter] = hashdict.get(letter,0)-1
        for val in hashdict.values():
            if val != 0:
                return False
        return True