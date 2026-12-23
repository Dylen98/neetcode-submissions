class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        count: int = 0
        max_count: int = 0

        for num in nums:
            count = count + 1 if num else 0
            max_count = count if count > max_count else max_count

        return max_count
