class Solution:
   
    def calPoints(self, operations: List[str]) -> int:
        
        score: list[int] = []

        for ops in operations:

            if ops == '+':
                score.append(score[-1] + score[-2])
            elif ops == 'D':
                score.append(score[-1] * 2)
            elif ops == 'C':
                score.pop()
            else:
                score.append(int(ops))
        return sum(score)


