class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""

        need = {}
        for char in t:
            need[char] = need.get(char, 0) + 1

        missing = len(t)
        left = 0
        best_start = 0
        best_len = len(s) + 1

        for right, char in enumerate(s):
            if char in need:
                if need[char] > 0:
                    missing -= 1
                need[char] -= 1

            while missing == 0:
                window_len = right - left + 1
                if window_len < best_len:
                    best_start = left
                    best_len = window_len

                outgoing = s[left]
                if outgoing in need:
                    need[outgoing] += 1
                    if need[outgoing] > 0:
                        missing += 1
                left += 1

        if best_len > len(s):
            return ""
        return s[best_start:best_start + best_len]