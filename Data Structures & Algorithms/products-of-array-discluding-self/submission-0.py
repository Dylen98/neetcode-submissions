class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        create the prefix produt array 
        calculate the difference between the right and left side if i 
        using a loop and append the produt to the output List
        """

        prefix = []
        product = 1
        for num in nums:
            prefix.append(product)
            product *= num 

        suffix = []    
        product = 1   
        for i in range(len(nums) -1,-1,-1):
            suffix.append(product)
            product *= nums[i] 
        suffix.reverse()
        answer = []
        for i in range(len(nums)):
            ans = prefix[i] * suffix[i]
            answer.append(ans)
        return answer

