import pandas as pd
import json
import matplotlib.pyplot as plt
from .expression_parser import ExpressionParser

def main():
    df = pd.read_csv("data/sample_data.csv")
    config = json.load(open("config/demo_config.json"))

    parser = ExpressionParser(df)
    x = parser.parse(config["x-values"])
    y = parser.parse(config["y-values"])

    print("X VALUES:\n", x)
    print("Y VALUES:\n", y)

    plt.plot(x, y, marker="o")
    plt.title("Expression Parser Demo")
    plt.xlabel("X values")
    plt.ylabel("Y values")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()
