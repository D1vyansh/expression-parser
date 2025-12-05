class MathTokenizer:
    """Tokenizes mathematical expressions into numbers, identifiers, and operators."""

    def __init__(self, expr):
        self.expr = expr.replace(" ", "")
        self.index = 0

    def tokens(self):
        tokens = []
        while self.index < len(self.expr):
            c = self.expr[self.index]

            # Numbers
            if c.isdigit() or c == ".":
                start = self.index
                while self.index < len(self.expr) and (self.expr[self.index].isdigit() or self.expr[self.index] == "."):
                    self.index += 1
                tokens.append(float(self.expr[start:self.index]))
                continue

            # Identifiers (columns)
            if c.isalpha() or c == "_":
                start = self.index
                while self.index < len(self.expr) and (self.expr[self.index].isalnum() or self.expr[self.index] == "_"):
                    self.index += 1
                tokens.append(self.expr[start:self.index])
                continue

            # Operators or parentheses
            tokens.append(c)
            self.index += 1

        return tokens
