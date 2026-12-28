import argparse
from importlib import import_module

parser = argparse.ArgumentParser()
parser.add_argument("design", choices=list("abc"))
parser.add_argument("events", help="P = passed, F = failed, S = skipped")
parser.add_argument("fmt", nargs="?", default="text")
args = parser.parse_args()
text, release = import_module(f"reporter.{args.design}").report(tuple(args.events), args.fmt)
print(text)
print("release:", release)
