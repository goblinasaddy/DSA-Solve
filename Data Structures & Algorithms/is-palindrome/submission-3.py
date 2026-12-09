class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        clean_string = "".join(ch for ch in s if ch.isalnum())

        clean_string = clean_string.lower()

        p,q = 0, len(clean_string)-1
        print(clean_string)
        while p<q:
            if clean_string[p]!=clean_string[q]: return False
            p+=1
            q-=1
        
        return True
        # print(clean_string)