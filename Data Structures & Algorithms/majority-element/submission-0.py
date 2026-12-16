class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        max_num = None
        count = 0

        for num in nums:
            if count == 0:
                max_num = num
                count +=1
            elif max_num != num:
                count-=1
            else:
                count +=1

        return max_num
        