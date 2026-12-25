# Plan 
# 1. Key - value : ASCII array -> String 
# 2. Ord(char) - Ord(A) = ASCII array
# 3. Compare those arrays and group similar ones 
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = defaultdict(list)
        for word in strs:
            freq = [0] * 26
            for char in word:
                freq[ord(char) - ord('a')] += 1
            dict[tuple(freq)].append(word)
        
        # Now return the dict
        return list(dict.values())

                