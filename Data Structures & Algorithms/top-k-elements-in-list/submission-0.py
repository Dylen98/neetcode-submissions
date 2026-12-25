class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_map = {}

        for num in nums:
            nums_map[num] = nums_map.get(num, 0) + 1
        
        map_sorted = sorted(nums_map.items(), key=lambda item: item[1], reverse=True)
        
        return [item[0] for item in map_sorted[:k]]