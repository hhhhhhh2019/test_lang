from myast import *
from lexer import lexer
from parser import parse
from eval_lazy import evaluable, eval



code = """
let
  f = a: x: if x == 0 then a else f (a + x) (x - 1);
in
  f 0 10
"""

tokens = lexer(code)

root = parse(tokens)

print(repr(root))

while evaluable(root):
    # print()
    root = eval(root)
    print(root)
    # print(repr(root))

print(root)
