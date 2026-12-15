class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        s = 0 
        e = len(nums)-1
        deleted_count = 0

        while s <= e:
            if nums[s] == val:
                nums[s] = 69

                #swap s with e
                temp = nums[s]
                nums[s] = nums[e]
                nums[e] = temp

                e-=1
                deleted_count +=1
            else:
                s+=1
        ans = len(nums)-deleted_count

        return ans
        