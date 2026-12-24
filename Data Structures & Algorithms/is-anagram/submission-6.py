class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_map, t_map = {}, {}

        for a, b in zip(s, t):
            s_map[a] = s_map.get(a, 0) + 1
            t_map[b] = t_map.get(b, 0) + 1

        return s_map == t_map