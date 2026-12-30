class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        '''
        bf
        - n^2 search, for each char, check all possible sub

        op
        - two pointers, sldiing window style
        - an array to track lengths (l to r)
        - when we end a ubstring reset l to r and add length to arr


        what if 
        - xyxxyzbzbbislxys
        where x is on both ends
        x : 4
        then we would also need to track what letters are in the sub arr
        so we can cehck freq 
        which would then get closer to n^2


        1. what if I ran 1 loop to track frequency of each char
        then we can only have a valid substring once we have met freq
        count inside of said sub arr

        '''

        freq = {}
        for c in s:
            freq[c] = freq.get(c, 0) + 1
        
        cur_chars = set() 
        l = 0
        r = 0
        sub_len = []
        while r < len(s) and l <= r:
            cur_chars.add(s[r])
            freq[s[r]] -= 1 # seen so we dec freq

            found = True
            for x in cur_chars:
                if freq[x] > 0:
                    # found all x's in this sub arr
                    found = False
                    break
            
            if found:
                cur_chars.clear()
                sub_len.append(r - l + 1)
                l = r + 1
            r += 1

        return sub_len

