# 
# Core algorithm:

# Instead of looking for prefix sum for every number, we will use 

# Sum(i,j) = Prefixsum[j] - Prefixsum[i]
# k = Prefixsum[j] - Prefixsum[i]
# Prefixsum[i] = Prefixsum[j] - k 

# Eg. we have 10 candles in total and we need to look if we collected 7 candles during consecutive days.
# Now instead of checking every subarray, we check when was the day we had 10 candles - when we had 3 candles.

# Use the hashmap to store the needed. dict[needed] -> count
# 

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        freq = defaultdict(int)
        freq[0] = 1
        curr,needed,count = 0,0,0
        for num in nums:
            curr += num
            needed = curr - k
            if needed in freq:
                count += freq[needed]
            freq[curr] += 1
        return count
