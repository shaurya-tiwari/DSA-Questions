class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        res = []
        n = len(nums)
        # Apna logic yahan likhein
        left = 0
        right = n-1

        for i in range(n-3):
            for j in range(i+1,n-2):
                left = j+1
                right = n-1
                while left<right:
                    sum = nums[i]+nums[j]+nums[left]+nums[right]
                    if sum < target:
                        left+=1
                    elif sum > target:
                        right-=1
                    else :
                        addinlist=[nums[i],nums[j],nums[left],nums[right]]
                        if addinlist not in res:
                            res.append(addinlist)
                        left+=1
                        right-=1
        return res


if __name__ == "__main__":
    sol = Solution()

    # Test Case 1 (Main example)
    nums1, target1 = [1, 0, -1, 0, -2, 2], 0
    print("Test 1 Output:  ", sol.fourSum(nums1, target1))
    print("Test 1 Expected: [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]\n")

    # Test Case 2 (Duplicate elements check)
    nums2, target2 = [2, 2, 2, 2, 2], 8
    print("Test 2 Output:  ", sol.fourSum(nums2, target2))
    print("Test 2 Expected: [[2, 2, 2, 2]]\n")

    # Test Case 3 (No match edge case)
    nums3, target3 = [1, 2, 3, 4], 100
    print("Test 3 Output:  ", sol.fourSum(nums3, target3))
    print("Test 3 Expected: []")