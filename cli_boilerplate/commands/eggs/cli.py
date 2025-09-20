"""
This is the main interface for the eggs command
"""

import argparse
import dataclasses

from cli_boilerplate import common_fun

try:
    from cli_boilerplate.commands.eggs import __version__ as VERSION
except ImportError:
    from eggs import __version__ as VERSION


@dataclasses.dataclass
class Bcolors:
    """
    Class for terminal colour
    """

    HEADER = "\033[95m"
    OKBLUE = "\033[94m"
    OKCYAN = "\033[96m"
    PASS = "\033[92m"
    WARNING = "\033[93m"
    FAIL = "\033[91m"
    ENDC = "\033[0m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"


DISCLAIMER = (
    f"This is an {Bcolors.UNDERLINE}internal utility{Bcolors.ENDC}"
    f" with {Bcolors.WARNING}no warranties or guarantees{Bcolors.ENDC} implied."
)


def main():
    """This is the entry poiny for the eggs command"""
    parser = argparse.ArgumentParser(epilog=f"{DISCLAIMER}")
    if __name__ == "__main__":
        parser.add_argument("--version", action="version", version=f"{VERSION}")
    parser.add_argument("--eggs", help="how many eggs")
    parser.add_argument(
        "--common", action="store_true", help="usage of a common library"
    )
    args = parser.parse_args()

    print(f"{DISCLAIMER}")

    if args.eggs:
        try:
            int(args.eggs)
        except ValueError:
            print("hey, you should give a numer of eggs!")
        else:
            print(f"eggs received {args.eggs} eggs")
    elif args.common:
        common_fun()


if __name__ == "__main__":
    main()
