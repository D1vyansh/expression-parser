import pandas as pd
from src.expression_parser import ExpressionParser

def test_pipeline_full():
    df = pd.DataFrame({
        "a": [1,2,3,4],
        "b": [10,20,30,40],
    })
    parser = ExpressionParser(df)

    expr = "select(a) | filter(a >= 2) | compute(a * 2)"
    result = parser.parse(expr)

    assert list(result) == [4, 6, 8]
