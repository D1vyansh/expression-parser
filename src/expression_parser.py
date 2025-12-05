import pandas as pd
import numpy as np
import re

from .tokenizer import MathTokenizer
from .math_parser import MathParser

OPS = {
    ">": lambda a, b: a > b,
    "<": lambda a, b: a < b,
    ">=": lambda a, b: a >= b,
    "<=": lambda a, b: a <= b,
    "==": lambda a, b: a == b,
    "!=": lambda a, b: a != b,
}

AGG_FUNCS = {
    "mean": np.mean,
    "sum": np.sum,
    "max": np.max,
    "min": np.min,
}

class ExpressionParser:

    def __init__(self, df):
        self.df = df.copy()

    def apply_filter(self, df, condition):
        pattern = r"(\w+)\s*(>=|<=|>|<|==|!=)\s*(.+)"
        col, op, val = re.match(pattern, condition).groups()

        try:
            val = float(val)
        except ValueError:
            val = val.strip('"').strip("'")

        return df[OPS[op](df[col], val)]

    def apply_compute(self, df, expr):
        tokens = MathTokenizer(expr).tokens()
        rpn = MathParser().to_rpn(tokens)
        result = MathParser().eval_rpn(rpn, df)
        return pd.DataFrame({"result": result})

    def parse(self, pipeline_str):
        steps = [s.strip() for s in pipeline_str.split("|")]
        df = self.df

        for step in steps:
            if step.startswith("select("):
                col = step[7:-1]
                df = df[[col]]

            elif step.startswith("filter("):
                cond = step[7:-1]
                df = self.apply_filter(df, cond)

            elif step.startswith("agg("):
                inside = step[4:-1]
                func, col = [x.strip() for x in inside.split(",")]
                df = AGG_FUNCS[func](df[col])

            elif step.startswith("compute("):
                expr = step[8:-1]
                df = self.apply_compute(df, expr)

        return df.squeeze()
