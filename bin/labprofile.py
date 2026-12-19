"""Where the lab profile is: the folder with the lab's IDENTITY.md and STYLE.md (and optionally venues/).

The plugin itself is public and lab-neutral. A lab keeps its profile privately and points the plugin at it.
First match wins:
  1. an explicit path (lab-run --profile, lab-rewrite --profile);
  2. $NEUROAI_LAB_PROFILE (a shared server sets it for everyone, e.g. in /etc/profile.d);
  3. ~/.config/neuroai-lab/profile/ (a personal copy);
  4. <plugin root>/profile.example/ (the generic stand-in shipped with the plugin).
A folder counts only if it holds IDENTITY.md. Venue cards are looked up in <profile>/venues/ first, then in the
plugin's venues/.
"""
from __future__ import annotations

import os
import pathlib

PLUGIN = pathlib.Path(__file__).resolve().parent.parent
EXAMPLE = PLUGIN / "profile.example"


def candidates(explicit=None):
    if explicit:
        yield pathlib.Path(explicit).expanduser()
    if os.environ.get("NEUROAI_LAB_PROFILE"):
        yield pathlib.Path(os.environ["NEUROAI_LAB_PROFILE"]).expanduser()
    yield pathlib.Path.home() / ".config" / "neuroai-lab" / "profile"
    yield EXAMPLE


def profile_dir(explicit=None) -> pathlib.Path:
    for folder in candidates(explicit):
        try:
            if (folder / "IDENTITY.md").is_file():
                return folder.resolve()
        except OSError:
            continue
    return EXAMPLE


def is_example(folder) -> bool:
    return pathlib.Path(folder).resolve() == EXAMPLE.resolve()


def file(name, explicit=None) -> pathlib.Path:
    """IDENTITY.md or STYLE.md of the profile; STYLE.md falls back to the example's when the profile has none."""
    folder = profile_dir(explicit)
    path = folder / name
    return path if path.is_file() else EXAMPLE / name


def venue(name, explicit=None) -> pathlib.Path:
    own = profile_dir(explicit) / "venues" / f"{name}.md"
    return own if own.is_file() else PLUGIN / "venues" / f"{name}.md"


if __name__ == "__main__":
    import sys
    folder = profile_dir(sys.argv[1] if len(sys.argv) > 1 else None)
    print(folder, "(the example profile: generic)" if is_example(folder) else "")
