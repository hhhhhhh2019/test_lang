from myast import *
from lexer import lexer
from parser import parse
from eval_lazy import evaluable, eval



code = """
let
  f = 2;
in
  f
"""

tokens = lexer(code)

print(tokens)

root = parse(tokens)

print(root)


# root = App(
#     App(
#         Id('f'),
#         Number(0)
#     ),
#     Number(10)
# ).with_env({
#     'f':
#     Func(
#         'a',
#         Func(
#             'x',
#             Cond(
#                 Eq(Id('x'), Number(0)),
#                 Id('a'),
#                 App(
#                     App(
#                         Id('f'),
#                         Sum(
#                             Id('a'),
#                             Id('x')
#                         )
#                     ),
#                     Sub(
#                         Id('x'),
#                         Number(1)
#                     )
#                 )
#             )
#         )
#     )
# })

# print(repr(root))

# while evaluable(root):
#     # print()
#     root = eval(root)
#     # print(root)
#     # print(repr(root))

# print(root)
