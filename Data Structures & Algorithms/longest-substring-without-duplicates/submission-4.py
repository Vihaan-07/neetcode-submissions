class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        current_sub = set()
        longest = 0
        start = 0
        for idx, val in enumerate(s):
            # print(f"Current set: {current_sub}")
            if val not in current_sub:
                # print(f"New char found! {val}")
                current_sub.add(val)
                longest = max(longest, len(current_sub))
            else:
                c = start
                for i in range(c, idx):
                    start += 1
                    # print(f"Checking dupe between {val}, {s[i]} which is found at indx {i}")
                    if s[i] == val:
                        break
                    # print(f"Removing {s[i]} from current set")
                    current_sub.remove(s[i])
                    

        
        return max(longest, len(current_sub))





