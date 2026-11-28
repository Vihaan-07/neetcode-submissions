class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        curr_win = dict()
        res = 0
        l = r = 0

        for r in range(len(s)):
            curr_win[s[r]] = curr_win.get(s[r], 0) + 1
            while (r-l+1) - (max(curr_win.values())) > k:
                # slide the window by 1 from the left
                curr_win[s[l]] -= 1
                l += 1
            
            res = max(res, r-l+1)
        
        return res

