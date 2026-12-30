class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_list = []
        indices = {}
        for s in strs:
            indices.setdefault(''.join(sorted(s)), []).append(s)

        return list(indices.values())
        