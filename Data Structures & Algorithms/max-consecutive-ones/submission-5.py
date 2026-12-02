class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        length_counter=0
        max_length = 0
        for i, num in enumerate(nums):
            if num==1:
                length_counter+=1
            if num==1 and i == len(nums)-1:
                if length_counter>max_length:
                    max_length=length_counter
            if num == 0:
                if length_counter>max_length:
                    max_length=length_counter
                length_counter=0
            
        return max_length