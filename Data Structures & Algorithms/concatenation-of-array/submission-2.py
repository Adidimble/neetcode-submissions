class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        output = [0]*(len(nums)*2)
        n = len(nums)
        for i in range(len(nums)):
            output[i] = nums[i]
            output[i+n] = nums[i]
        
        return(output)
