class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # group of anagrams
        # use map

        anagram = defaultdict(list)

        for w in strs:
            sort = "".join(sorted(w))

            anagram[sort].append(w)
        
        return list(anagram.values())
        