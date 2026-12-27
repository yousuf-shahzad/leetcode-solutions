# leetcode 88: merge two sorted lists
# in the end, was able to reach a solutin for O(m+n)


class Solution:
    # def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
    #     """
    #     Do not return anything, modify nums1 in-place instead.
    #     """
    #     # m -> len list1, n -> len list2
    #     # we have two lists, nums1 and nums2 
    #     # they are pre sorted in non decreasing 
    #     # compare the values of 1st and 2nd
    #     tracked = 0
    #     while (len(nums2) != 0):
    #         if tracked >= m:
    #             nums1[tracked] = nums2.pop(0)
    #             tracked += 1
    #         elif nums1[tracked] < nums2[0]:
    #             tracked += 1
    #         elif nums1[tracked] >= nums2[0]:
    #             temp = nums1[tracked]
    #             nums1[tracked] = nums2[0]
    #             nums2[0] = temp
    #             m += 1
    #             del nums1[-1]
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # m -> len list1, n -> len list2
        # we have two lists, nums1 and nums2 
        # they are pre sorted in non decreasing 
        # compare the values of 1st and 2nd
        nums1end = m - 1
        nums2end = n - 1
        listend = m + n - 1
        while (nums2end >= 0):
            if nums1end < 0 or nums1[nums1end] < nums2[nums2end]:
                nums1[listend] = nums2[nums2end]
                nums2end -= 1
            elif nums1[nums1end] > nums2[nums2end]:
                nums1[listend] = nums1[nums1end]
                nums1end -= 1
            else:
                nums1[listend] = nums2[nums2end]
                nums2end -= 1
            listend -= 1

            
            

sol = Solution()
nums1 = [1,2,3,0,0,0]
n1 = 3
n2 = 3
nums2 = [2,5,6]
(sol.merge(nums1, n1, nums2, n2))
print(nums1)