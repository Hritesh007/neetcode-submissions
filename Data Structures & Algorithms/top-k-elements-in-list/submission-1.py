class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        indices = {}
        for num in nums:
            indices[num] = 1 + indices.get(num, 0)


        sorted_indices = sorted(indices, key=lambda x: indices[x], reverse=True)
        return sorted_indices[:k]

        
            
        