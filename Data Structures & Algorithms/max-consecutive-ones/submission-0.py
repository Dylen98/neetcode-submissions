class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        count: int = 0
        max_count: int = 0

        for num in nums:
            if num:
                count += 1
            else:
                count = 0
            max_count = count if count > max_count else max_count

        return max_count
