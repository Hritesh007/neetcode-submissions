class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        indices = {}
        for n in nums:
            if n in indices:
                indices[n] += 1
            else:
                indices[n] = 1

        sorted_indices = sorted(indices, key=lambda x: indices[x], reverse=True)
        return sorted_indices[:k]

        
            
        