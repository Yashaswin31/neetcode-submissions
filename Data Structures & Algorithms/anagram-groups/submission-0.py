class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def merge(a,b):
            result=[]
            i=j=0
            while i<len(a) and j<len(b):
                if a[i]<=b[j]:
                    result.append(a[i])
                    i+=1
                elif b[j]<a[i]:
                    result.append(b[j])
                    j+=1
            result.extend(a[i:])
            result.extend(b[j:])
            return result
   
        def sort(x):
            x=list(x)
            if len(x)<=1:
                return x
            mid=len(x)//2
            left=x[:mid]   
            right=x[mid:] 
            sorted_left=sort(left)
            sorted_right=sort(right)
            return merge(sorted_left,sorted_right)
        answer=[]
        sorted_word_groups={}
        for word in range(len(strs)):
            current_word=strs[word]
            sorted_char_list=sort(current_word)
            sorted_word="".join(sorted_char_list)
            if sorted_word not in sorted_word_groups:
                sorted_word_groups[sorted_word]=[]
            sorted_word_groups[sorted_word].append(current_word)
        
        for key in sorted_word_groups:
            answer.append(sorted_word_groups[key])
        return answer