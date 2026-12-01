class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        groups = {}

        for ele in strs:

            ele_sorted = "".join(sorted(ele))

            if ele_sorted in groups:
                groups[ele_sorted].append(ele)
            
            else:
                groups[ele_sorted] = [ele]
            
        final_list = []
        for key,val in groups.items():
            final_list.append(val)

        return sorted(final_list)
        

