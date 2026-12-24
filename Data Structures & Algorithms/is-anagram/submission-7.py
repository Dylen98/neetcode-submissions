class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        counter_map = {}

        for a, b in zip(s, t):
            counter_map[a] = counter_map.get(a, 0) + 1
            counter_map[b] = counter_map.get(b, 0) - 1
        
        return all(0 == value for value in counter_map.values())
            
            
        
        