import click
# load the data
from palmerpenguins import load_penguins


@click.command()
@click.option("--output", required=True, help="where penguins gets saved")
def main(output):
    penguins = load_penguins()
    penguins.to_csv(output, index=False)


if __name__ == "__main__":
    main()