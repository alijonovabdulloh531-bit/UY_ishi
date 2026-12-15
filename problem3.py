from collections import Counter
def rearrange_by_frequency(nums: list[int]):
   sanoq=Counter(nums)
   return sorted(nums,key=lambda x: sanoq[x],reverse=True)


print(rearrange_by_frequency([4, 5, 6, 5, 4, 3, 4]))