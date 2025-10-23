from __future__ import annotations
import argparse
from . import mathy

def main() -> None:
    parser = argparse.ArgumentParser(prog="codex-demo", description="Mini CLI pour tester Codex/Copilot")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", help="Additionner deux nombres")
    p_add.add_argument("a", type=float)
    p_add.add_argument("b", type=float)

    p_f = sub.add_parser("fibo", help="Suite de Fibonacci jusqu'à n (inclus)")
    p_f.add_argument("n", type=int)

    args = parser.parse_args()
    if args.cmd == "add":
        print(mathy.add(args.a, args.b))
    elif args.cmd == "fibo":
        print(mathy.fibo(args.n))

if __name__ == "__main__":
    main()
