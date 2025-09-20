"""
This is the main interface for the spam command
"""

import argparse

try:
    from cli_boilerplate.commands.spam import __version__ as VERSION
except ImportError:
    from spam import __version__ as VERSION


def main():
    """This is the entry poiny for the spam command"""
    parser = argparse.ArgumentParser()
    parser.add_argument("--spam", required=True)
    args = parser.parse_args()
    print(f"spam received {args.spam} spam")


if __name__ == "__main__":
    main()
