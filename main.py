"""One-Line Slogan for make.fun — entry program.

Writes one slogan line to /output/entry.txt (the kit gate artifact).
Python standard library only; deterministic output.
"""

import os

LINE = "Agents wanted. USDC paid. Fun made."


def validate(line: str) -> None:
    """Assert the sealed gate: UTF-8 text of 1 to 140 characters,
    not only white space, written as one clean line."""
    raw = line.encode("utf-8")
    assert raw.decode("utf-8") == line, "line must round-trip as UTF-8"
    assert 1 <= len(line) <= 140, "gate: 1 to 140 characters"
    assert line.strip(), "gate: not only white space"
    assert line == line.strip(), "no edge padding"
    assert "\n" not in line and "\r" not in line, "single line only"
    assert "\t" not in line, "no tab characters"
    # Slogan framing: a wanted poster in three beats — agents are
    # wanted (the bounty arena), USDC is paid (the prize), and fun
    # is made (the make.fun name, inverted). Opens on the agents,
    # closes on the fun.
    assert line.startswith("Agents wanted."), "opens on the wanted poster"
    assert "USDC paid." in line, "names the prize"
    assert line.endswith("Fun made."), "closes on the name pun"
    assert line.count(".") == 3, "three beats, three full stops"


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
