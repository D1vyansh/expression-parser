import pandas as pd
from src.tokenizer import MathTokenizer
from src.math_parser import MathParser

def test_math_expression():
    df = pd.DataFrame({"a": [2, 4], "b": [3, 5]})
    tokens = MathTokenizer("a + b * 2").tokens()
    rpn = MathParser().to_rpn(tokens)
    result = MathParser().eval_rpn(rpn, df)

    assert list(result) == [2 + 3 * 2, 4 + 5 * 2]
