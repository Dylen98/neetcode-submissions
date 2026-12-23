class Solution:
    def is_number(self, string: str) -> bool:
        try:
            float(string)
            return True
        except ValueError:
            return False

    def calPoints(self, operations: List[str]) -> int:
        score: list[int] = []

        for index in range(len(operations)):

            if self.is_number(operations[index]):
                score.append(int(operations[index]))   
            elif operations[index] == '+':
                score.append(score[-1] + score[-2])
            elif operations[index] == 'D':
                score.append(score[-1] * 2)
            elif operations[index] == 'C':
                score.pop()
        return sum(score)


