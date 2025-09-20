# cli boilerplate

This is a boilerplate repo to build a generic cli tool.

The idea is to have multiple commands, each one independently releasable.

## Project structure

In the subfolder `commands` are collected all the commands available as individual folder.
The  `__init__.py` of each commands should contains a `DESCRIPTION` used for the help screen of the main tool.

## Install

The main tool shall be installed with

```bash
pip install .
```

## Build

To built all the available subcommands as a single sharable `.exe`, there is the

```bash
python build.py --all
```

while with

```bash
python build.py spam
```

you just build the `spam` command.
