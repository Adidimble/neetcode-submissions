class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min_len = 100000
        curr = 0
        output = ""
        for word in strs:
            if len(word) < min_len:
                min_len = len(word)
        
        #compared prev and curr prefix of each words and if all are same
        #then only added them to the output
        while curr != min_len:
            prev = word[0:curr+1]
            for word in strs:
                curr_word = word[0:curr+1]
                if prev != curr_word:
                    return output
            
            output=curr_word
        
            curr+=1 

        return output