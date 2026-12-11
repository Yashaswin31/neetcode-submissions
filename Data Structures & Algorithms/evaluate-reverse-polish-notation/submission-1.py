class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def evaluator(token:list):
            num = 0
            if token[2] == "+":
                num = int(token[0]) + int(token[1])
            elif token[2] == "-":
                num = int(token[0]) - int(token[1])
            elif token[2] == "*":
                num = int(token[0]) * int(token[1])
            elif token[2] == "/":
                num = int(token[0]) / int(token[1])
            token[0] = num
            token.pop(1)
            token.pop(1)
            return token[0]
        evaluate = {"+", "-", "*", "/"}
        while len(tokens) >= 3:
            token = []
            for i in range(len(tokens)):
                if tokens[i] in evaluate:
                    token.append(tokens[i-2])
                    token.append(tokens[i-1])
                    token.append(tokens[i])
                    tokens.pop(i)
                    tokens.pop(i-1)
                    tokens.pop(i-2)
                    new_element = evaluator(token)
                    tokens.insert(i-2, new_element)
                    break
        return int(tokens[0])