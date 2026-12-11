class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        iterate the list
        for each i -> sort it -> sorted string as key and calue: list of unmodified i
        """
        store = {}
        output = []
        for i in strs:
            sort_i = "".join(sorted(i))
            if sort_i not in store.keys():
                store[sort_i] = []
            store[sort_i].append(i)

        
        for item in store.values():
            output.append(item)

        return output

        
        


        