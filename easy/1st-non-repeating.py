class Solution: 
    def firstNonRepeating(self, s): 
        freq = {} 
        result = [] 
 
        for ch in s: 
            freq[ch] = freq.get(ch, 0) + 1 
 
            found = False 
            for key in freq: 
                if freq[key] == 1: 
                    result.append(key) 
                    found = True 
                    break 
 
            if not found: 
                result.append('#') 
 
        return "".join(result)
    
obj = Solution()
print(obj.firstNonRepeating("aabbccde"))