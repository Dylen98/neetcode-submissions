class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        nums_map: dict[int] = {}

        for index, value in enumerate(nums):
            
            difference = target - value
            if difference in nums_map:
                return [nums_map[difference], index]
            nums_map[value] = index
              
            

          
