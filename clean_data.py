import click
import pandas as pd


@click.command()
@click.option("--input")
@click.option("--output")
def main(input, output):
    df = pd.read_csv(input)
    penguins = df.dropna()
    penguins.to_csv(output, index=False)

if __name__ == "__main__":
    main()