"""
The main netry point for cli-boilerplate
"""

import os
import sys
import importlib
import importlib.util

from cli_boilerplate import __version__ as VERSION


def cli_help():
    """The help screan generation"""
    # Path to the commands directory
    commands_dir = os.path.join("cli_boilerplate", "commands")

    # Collect subcommand descriptions
    subcommands = []
    for name in os.listdir(commands_dir):
        sub_path = os.path.join(commands_dir, name)
        init_path = os.path.join(sub_path, "__init__.py")
        if os.path.isdir(sub_path) and os.path.exists(init_path):
            spec = importlib.util.spec_from_file_location(
                f"cli_boilerplate.commands.{name}", init_path
            )
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            description = getattr(module, "DESCRIPTION", "No description available")
            subcommands.append((name, description))

    # Generate help text
    help_text = "Available subcommands:\n"
    for name, desc in subcommands:
        help_text += f"  {name:<15} {desc}\n"

    print(help_text)


def main():
    """Main entrypoint for cli-boilerplate"""
    if len(sys.argv) == 2:
        if sys.argv[1] in ["-h", "--help"]:
            print(f"Usage: {sys.argv[0].split(os.sep)[-1]} <subcommand> [options]")
            cli_help()
            sys.exit(0)
        if sys.argv[1] in ["-v", "--version"]:
            print(f"{VERSION}")
            sys.exit(0)

    subcommand_name = sys.argv[1]
    try:
        # Dynamically import the subcommand module
        subcommand = importlib.import_module(
            f"cli_boilerplate.commands.{subcommand_name}.cli"
        )
        # Forward all arguments except the main script name
        sys.argv = [subcommand_name] + sys.argv[2:]
        subcommand.main()
    except ModuleNotFoundError:
        print(f"Unknown subcommand: {subcommand_name}")
        sys.exit(1)


if __name__ == "__main__":
    main()
