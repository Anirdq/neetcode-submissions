class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,u = 0, len(nums)-1
        while l<=u:
            mid = (l+u)//2
            if nums[mid] > target:
                u = mid-1
            elif nums[mid] < target:
                l = mid+1
            else:
                return mid
        return -1