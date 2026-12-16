class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic1 = {}
        for i in range(len(strs)):
            word = word = ''.join(sorted(strs[i]))
            if word not in dic1:
                dic1[word] = [strs[i]]
            else:
                dic1[word].append(strs[i])
        return list(dic1.values())            