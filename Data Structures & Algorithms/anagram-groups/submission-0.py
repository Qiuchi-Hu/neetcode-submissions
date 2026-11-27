class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        record = {}
        for s in strs:
            count = [0]*26
            for c in s:
                count[ord(c)-ord('a')]+=1
            key = ""
            for i in range(26):
                if count[i]!=0:
                    character = chr(ord('a')+i)
                    num = str(count[i])
                    key = key+character+num
            if key in record:
                record[key].append(s)
            else:
                record[key] = [s]
        
        return list(record.values())


