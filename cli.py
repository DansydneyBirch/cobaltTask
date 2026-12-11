import sys


def run(argv: list[str] | None = None) -> int:
      args = sys.argv[1:] if argv is None else argv
      return 0 if args is not None else 1
  
