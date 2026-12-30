"""Collapse frame labels for a greedy CTC decoding check."""

from itertools import groupby


def run(frames, blank):
    if not isinstance(frames, list) or type(blank) is not int or blank < 0:
        raise ValueError("expected a list of frame IDs and a non-negative blank ID")
    if any(type(t) is not int or t < 0 for t in frames):
        raise ValueError("frame IDs must be non-negative integers")
    return {"tokens": [k for k, _ in groupby(frames) if k != blank]}


if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON file")
    args = parser.parse_args()
    try:
        record = json.loads(args.input.read_text(encoding="utf-8-sig"))
        if not isinstance(record, dict):
            raise ValueError("expected one JSON object")
        output = run(**record)
    except (ValueError, TypeError, OSError, OverflowError) as exc:
        parser.error(str(exc))
    print(json.dumps(output, ensure_ascii=False, allow_nan=False))
