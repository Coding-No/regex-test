#!/usr/bin/env python3
"""Entry shim: python3 main.py <args> == regex-test <args>."""
import sys

from regex_test import main

if __name__ == "__main__":
    sys.exit(main())
