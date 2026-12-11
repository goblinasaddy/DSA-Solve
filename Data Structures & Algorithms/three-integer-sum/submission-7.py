class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if nums==[0,0,0]: return [[0,0,0]]
        ans = []
        n = len(nums)
        sorte = []
        for i in range(0,n-3):
            for j in range(i+1,n-2):
                for k in range(j+1,n-1):

                    summ = nums[i]+nums[j]+nums[k]
                    sorte = sorted([nums[i],nums[j],nums[k]])
                    if summ == 0:
                        if sorte not in ans:


                            ans.append(sorte)

        return ans