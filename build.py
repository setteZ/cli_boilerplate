import os
import sys
import subprocess

COMMANDS_DIR = os.path.join("cli_boilerplate", "commands")


def build_subcommand(name):
    entry_script = os.path.join(COMMANDS_DIR, name, "cli.py")
    if os.path.exists(entry_script):
        subprocess.run(["pyinstaller", "--onefile", "--name", name, entry_script])
    else:
        print(f"Entry script not found for subcommand: {name}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python build.py <subcommand> or --all")
        return

    if sys.argv[1] == "--all":
        for name in os.listdir(COMMANDS_DIR):
            sub_path = os.path.join(COMMANDS_DIR, name)
            if os.path.isdir(sub_path):
                build_subcommand(name)
    else:
        build_subcommand(sys.argv[1])


if __name__ == "__main__":
    main()
