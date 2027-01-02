class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        '''

        bf
        - nested loop, for each each itme, have a while loop, until everything from
        - current item to last appereacne of that item and find the lastest end of 
        -items in that range
        for i in s:
            for j = i
                last apperance is 4
                for k 0-last_app
                    find lastst ending char in that range and thats the sub string 
                    set i = last ending char, 
        op
        1. find last appereacne for eahc char, use dict 
        2. walk through arr, check if i < max_end(which changes based on what we see, e.g if x last is 4, but before 4 we hit y, and y's last is 6 we go update to 6)
        3. once we get to that max_end, we append max_end to the list, and then reset it

        [a,a,a]
        {a : 2}
        max_end = 2
        append 2 + 1 > [3]
        loop ends
        return [3]
        
        "abcabc"
        {a : 3} {b: 4} {c : 5} 
        max_end = 0

        loop
        'a' i 0
        me = 3
        i >= me? no continue

        'b' i 1
        me = 4
        i >= 4? 

        'c' i 2
        me = 5
        2 >= 5?

        'a' i 3
         3 >= 5

        'b' i 4
        4 >= 5

        'c' i5 
        5 >= 5? true
        append 5 + 1 > [6]
        m_e = 0

        loop end
        reutnr [6]

        '''

        end = {}
        for i in range(0, len(s)):
            end[s[i]] = i
        mx_end = 0
        sub_c = []
        last_end_i = 0
        for j in range(0, len(s)): 
            if end[s[j]] > mx_end:
                mx_end = end[s[j]]

            if mx_end <= j:
                # end of substring

                sub_l = (mx_end + 1) - last_end_i  # 10 + 1 - 5 = 6
                sub_c.append( sub_l)
                mx_end = 0
                last_end_i = j + 1
        
        return sub_c




