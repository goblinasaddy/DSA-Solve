class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        p,q = 0, len(numbers)-1

        while p<q:
            summ = numbers[p]+numbers[q]

            if summ<target: p+=1
            elif summ>target: q-=1

            else: return [numbers[p],numbers[q]]