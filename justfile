list:
    just --list

test arg1="":
    uv run -m pytest {{arg1}}

blitz:
    uv run tests/blitz.py
