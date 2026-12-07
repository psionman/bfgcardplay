import inspect
from pathlib import Path
from typing import NamedTuple


class FrameInfo(NamedTuple):
    depth: int
    module: str | None
    classname: str | None
    function: str
    filename: str
    lineno: int


def get_call_stack(skip: int = 1) -> list[FrameInfo]:
    """
    Return the current call stack in a nice structured format.

    skip=1  → skips this helper itself (recommended)
    skip=0  → includes the get_call_stack frame
    """
    stack = []

    for depth, frame_info in enumerate(inspect.stack()[skip:]):
        frame = frame_info.frame

        # Module
        module = inspect.getmodule(frame)
        module_name = module.__name__ if module else None

        # Class name (if any)
        classname = None
        if "self" in frame.f_locals:
            classname = type(frame.f_locals["self"]).__name__
        elif "cls" in frame.f_locals:
            cls = frame.f_locals["cls"]
            classname = cls.__name__ if hasattr(cls, "__name__") else str(cls)

        stack.append(
            FrameInfo(
                depth=depth,
                module=str(Path(module_name).stem) if module_name else None,
                classname=classname,
                function=frame_info.function,
                filename=str(Path(frame_info.filename).stem),
                lineno=frame_info.lineno,
            )
        )

    return stack


def call_stack(skip: int = 1, max_frames: int = 20) -> str:
    """Return a nicely formatted string of the call stack."""
    stack = get_call_stack(skip=skip + 1)  # +1 to also skip this formatter

    lines = []
    for i, frame in enumerate(stack[:max_frames]):
        # Build "module.Class.function" style name
        parts = []
        if frame.module and frame.module != "__main__":
            parts.append(frame.module)
        if frame.classname:
            parts.append(frame.classname)
        parts.append(frame.function)

        location = ".".join(parts)
        file_line = f"{frame.filename}:{frame.lineno}"

        # Indent to show depth
        indent = "  " * frame.depth
        lines.append(f"{indent}→ {location}  ({file_line})")

    if len(stack) > max_frames:
        lines.append(f"  ... and {len(stack) - max_frames} more frames")

    return "\n".join(lines)
