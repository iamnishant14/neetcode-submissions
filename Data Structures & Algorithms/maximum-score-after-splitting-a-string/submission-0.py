class Solution:
    def maxScore(self, s: str) -> int:
        size = len(s)
        totalOnes = 0
        for char in s:
            if int(char)==1:
                totalOnes+=1
        leftOnes,maxSum = 0,0
        for index in range(0,size-1):
            if int(s[index])==1:
                leftOnes+=1
            rightOnes = totalOnes - leftOnes
            leftZeroes = index+1 - leftOnes
            currentSum = rightOnes + leftZeroes
            maxSum = max(maxSum,currentSum)
        return maxSum
