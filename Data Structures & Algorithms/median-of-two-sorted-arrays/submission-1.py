class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        def kth(k, i1, i2):
            if i1 >= len(nums1):
                return nums2[k+i2-1]
            elif i2 >= len(nums2):
                return nums1[k+i1-1]
            elif k == 1:
                return min(nums1[i1], nums2[i2])

            
            j1 = min(k // 2, len(nums1)-i1)
            j2 = min(k // 2, len(nums2)-i2)
            if nums1[i1 + j1 - 1] <= nums2[i2 + j2 - 1]:
                return kth(k-j1, i1 + j1, i2)
            else:
                return kth(k-j2, i1, i2 + j2)
        m, n = len(nums1), len(nums2)
        if (m+n) % 2 == 1:
            return kth((m+n)//2+1, 0, 0)
        else:
            return (kth((m+n) // 2, 0, 0) + kth((m+n) // 2+1, 0, 0) )/ 2