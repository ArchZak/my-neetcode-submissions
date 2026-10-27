class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        """
        happy string:
            only letters a, b, c
            cant have aaa, bbb, ccc
            can only have max a of 'a', b of 'b', c of 'c'

        3 ints ^^
        return the longest possible happy string

        constraints:
            a,b,c are at least 0
            return string if possible, any of longest work, and then empty if not
            dont need to use all characters
        
        approach:
            freqs = a: occurences
            sliding window trailing behind to check substring

            heap: (count, 'a'), (count 'b')

        literal:
            heap = [(count, letter),..,..]
            while we have a heap
                add to the string whatever we have most of rn
                    
                if substring is about to happen, look for the second. check if valid
        """
        heap = []
        if a > 0:
            heap.append((-a, 'a'))
        if b > 0:
            heap.append((-b, 'b'))
        if c > 0:
            heap.append((-c, 'c'))
        
        heapq.heapify(heap)
        answer = ""
        while heap:
            curr_counter, curr_letter = heapq.heappop(heap)
            if len(answer) >= 2 and curr_letter == answer[-1] and curr_letter == answer[-2]:
                #if the last two letters are equal to our curr letter
                if heap:
                    second_counter, second_letter = heapq.heappop(heap)
                    answer+=second_letter
                    second_counter+=1

                    if second_counter < 0:
                        heapq.heappush(heap, (second_counter, second_letter))         

                else:
                    return answer
            else:
                #otw normal, just add
                answer+=curr_letter
                curr_counter+=1
                if curr_counter >= 0:
                    continue
            heapq.heappush(heap, (curr_counter, curr_letter))

        return answer

