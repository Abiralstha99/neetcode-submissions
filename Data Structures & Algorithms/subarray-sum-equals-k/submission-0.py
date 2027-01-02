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
