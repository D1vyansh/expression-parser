import pandas as pd
from src.expression_parser import ExpressionParser

def test_filtering():
    df = pd.DataFrame({"x": [1,2,3,4]})
    parser = ExpressionParser(df)
    result = parser.parse("select(x) | filter(x > 2)")
    assert list(result) == [3, 4]
