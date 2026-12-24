class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majory_map: dict[int: int] = {}
     
        for num in nums:
            if num not in majory_map:
                majory_map[num] = 1
            else:
                majory_map[num] += 1

        return max(majory_map, key=majory_map.get)
