class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        k_freq={}
        output = []
        for i in nums:
            if i not in k_freq.keys():
                k_freq[i] = 1
            else:
                k_freq[i] += 1
        new_dict = dict(sorted(k_freq.items(), key=lambda item:item[1], reverse=True))
        for i in new_dict.keys():
            if len(output) < k:
                output.append(i)
        return output



        

        