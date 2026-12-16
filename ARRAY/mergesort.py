class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # Write your logic here
        nums1point = m-1
        nums2point = n-1

        write = m+n-1
        while nums1point>=0 and nums2point>=0:
            if nums1[nums1point]>nums2[nums2point]:
                nums1[write] = nums1[nums1point]
                nums1point-=1
            else :
                nums1[write] = nums2[nums2point]
                nums2point-=1
            write-=1
        while nums2point >= 0:
            nums1[write] = nums2[nums2point]      # Place leftover nums2 value directly
            nums2point -= 1                       # Shift nums2 pointer left
            write -= 1

            


                





if __name__ == "__main__":
    sol = Solution()

    # Test Case 1: Standard merge
    nums1, m = [1, 2, 3, 0, 0, 0], 3
    nums2, n = [2, 5, 6], 3
    sol.merge(nums1, m, nums2, n)
    print("Test 1 Output:  ", nums1)
    print("Test 1 Expected: [1, 2, 2, 3, 5, 6]\n")

    # Test Case 2: nums2 is empty
    nums1, m = [1], 1
    nums2, n = [], 0
    sol.merge(nums1, m, nums2, n)
    print("Test 2 Output:  ", nums1)
    print("Test 2 Expected: [1]\n")

    # Test Case 3: nums1 has 0 real elements (only placeholder 0)
    nums1, m = [0], 0
    nums2, n = [1], 1
    sol.merge(nums1, m, nums2, n)
    print("Test 3 Output:  ", nums1)
    print("Test 3 Expected: [1]")