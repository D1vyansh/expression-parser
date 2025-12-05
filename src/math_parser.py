class MathParser:
    """Converts math expression tokens into Reverse Polish Notation (RPN)
       and evaluates them using a Pandas DataFrame."""

    precedence = {
        "+": 1, "-": 1,
        "*": 2, "/": 2
    }

    def to_rpn(self, tokens):
        output, ops = [], []

        for token in tokens:
            if isinstance(token, float) or (isinstance(token, str) and token.isidentifier()):
                output.append(token)

            elif token in "+-*/":
                while ops and ops[-1] != "(" and self.precedence.get(ops[-1], 0) >= self.precedence[token]:
                    output.append(ops.pop())
                ops.append(token)

            elif token == "(":
                ops.append(token)

            elif token == ")":
                while ops and ops[-1] != "(":
                    output.append(ops.pop())
                ops.pop()

        while ops:
            output.append(ops.pop())

        return output

    def eval_rpn(self, rpn, df):
        stack = []
        for token in rpn:
            if token in "+-*/":
                b = stack.pop()
                a = stack.pop()
                if token == "+": stack.append(a + b)
                if token == "-": stack.append(a - b)
                if token == "*": stack.append(a * b)
                if token == "/": stack.append(a / b)

            else:
                if isinstance(token, float):
                    stack.append(token)
                else:
                    stack.append(df[token])  # column reference

        return stack[0]
