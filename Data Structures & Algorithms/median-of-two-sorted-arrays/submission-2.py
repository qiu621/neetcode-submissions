class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        def kth(k, i1, i2):
            if i1 >= m:
                return nums2[i2+k-1]
            elif i2 >= n:
                return nums1[i1+k-1]
            elif k == 1:
                return min(nums1[i1+k-1], nums2[i2+k-1])
            
            j1 = min(i1 + k // 2, m) - 1
            j2 = min(i2 + k // 2, n) - 1
            if nums2[j2] >= nums1[j1]:
                return kth(k-(j1-i1+1), j1+1, i2)
            else:
                return kth(k-(j2-i2+1), i1, j2+1)

        m, n = len(nums1), len(nums2)

        if (m+n)%2 == 1:
            return kth((m+n)//2+1, 0, 0)
        return (kth((m+n) // 2, 0, 0) + kth((m+n) // 2 + 1, 0, 0))/2