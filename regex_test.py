#!/usr/bin/env python3
"""regex-test - poke at a regex from the shell: matches, groups, substitutions."""
import argparse
import re
import sys


def main(argv=None):
    p = argparse.ArgumentParser(prog="regex-test",
                                description="test a regex against text: matches, groups, subs")
    p.add_argument("pattern", help="regex pattern")
    p.add_argument("text", help="text to search (or - for stdin)")
    p.add_argument("-i", "--ignore-case", action="store_true")
    p.add_argument("-c", "--count", action="store_true", help="print number of matches")
    p.add_argument("-g", "--groups", action="store_true", help="show capture groups")
    p.add_argument("--sub", metavar="REPL", help="substitute matches (\\1..\\9 and \\n \\t supported)")
    args = p.parse_args(argv)

    text = sys.stdin.read() if args.text == "-" else args.text
    flags = re.IGNORECASE if args.ignore_case else 0
    try:
        rx = re.compile(args.pattern, flags)
    except re.error as exc:
        print("bad pattern: %s" % exc, file=sys.stderr)
        return 2

    if args.sub is not None:
        repl = args.sub.replace("\\n", "\n").replace("\\t", "\t")
        out, n = rx.subn(repl, text)
        sys.stdout.write(out if out.endswith("\n") else out + "\n")
        print("substitutions: %d" % n)
        return 0

    matches = list(rx.finditer(text))
    if args.count:
        print(len(matches))
        return 0
    if not matches:
        print("no match")
        return 1
    for m in matches:
        line = text.count("\n", 0, m.start()) + 1
        if args.groups and m.groups():
            shown = ", ".join("%s=%r" % (i + 1, g) for i, g in enumerate(m.groups()))
            print("line %d: %r  [%s]" % (line, m.group(0), shown))
        else:
            print("line %d: %r" % (line, m.group(0)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
