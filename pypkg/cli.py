import argparse

parser = argparse.ArgumentParser(
    description="Pypkg - A simple python package setup tool"
)
parser.add_argument(
    "project_name", type=str, metavar="PACKAGE_NAME", help="The name of the Package"
)

args = parser.parse_args()
