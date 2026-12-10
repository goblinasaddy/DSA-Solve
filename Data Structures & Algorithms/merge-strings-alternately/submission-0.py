class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        p = 0 
        word = ""

        while p<len(word1) and p<len(word2):

            word += word1[p] + word2[p]

            p+=1

        word += word1[p:len(word1)] or word2[p:len(word2)]
        print(word)
        return word