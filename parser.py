#!/usr/bin/env python3


from typing import Callable
from dataclasses import dataclass
from lexer import TokenType
from myast import *


class Shift:
    def __init__(self, expected: set[TokenType] | None = None):
        self.expected = expected

class Reduce:
    def __init__(self, count: int, func: Callable[[list[ASTNode]], ASTNode]):
        self.count = count
        self.func = func



@dataclass
class Rule:
    tokens: list[TokenType]
    lookahead: set[TokenType] | None
    action: Shift | Reduce

    def check(self, tokens: list[TokenType], lookahead: TokenType) -> bool:
        if len(tokens) < len(self.tokens):
            return False

        if self.lookahead is not None and lookahead not in self.lookahead:
            return False

        return self.tokens == tokens[-len(self.tokens):]


VAL_START = {TokenType.NUM, TokenType.ID, TokenType.LBR}
E8_START = VAL_START
E7_START = E8_START | {TokenType.MINUS}
E6_START = E7_START
E5_START = E6_START
E4_START = E5_START | {TokenType.NOT}
E3_START = E4_START
E2_START = E3_START
E1_START = E2_START
EXPR_START = E1_START | {TokenType.IF, TokenType.LET}
SETBODY_START = {TokenType.ID}

EXPR_AFTER = {TokenType.EOI, TokenType.RBR, TokenType.SEMICOLON, TokenType.THEN, TokenType.ELSE}
E1_AFTER = {TokenType.OR}
E2_AFTER = {TokenType.AND}
E3_AFTER = {TokenType.EQ, TokenType.NEQ, TokenType.LESS, TokenType.LEQ, TokenType.MORE, TokenType.MEQ}
E4_AFTER = None
E5_AFTER = {TokenType.PLUS, TokenType.MINUS}
E6_AFTER = {TokenType.STAR, TokenType.SLASH}
E7_AFTER = None
E8_AFTER = None
VAL_AFTER = None
SETBODY_AFTER = {TokenType.ID, TokenType.IN}

rules = [
    # 6
    Rule([TokenType.IF, TokenType.EXPR, TokenType.THEN, TokenType.EXPR, TokenType.ELSE, TokenType.EXPR], None, Reduce(
        6, lambda values: (TokenType.EXPR, Cond(values[1], values[3], values[5]))
    )),

    # 5
    Rule([TokenType.IF, TokenType.EXPR, TokenType.THEN, TokenType.EXPR, TokenType.ELSE], None, Shift(
        EXPR_START
    )),
    Rule([TokenType.SETBODY, TokenType.ID, TokenType.ASSIGN, TokenType.EXPR, TokenType.SEMICOLON], None, Reduce(
        5, lambda values: (TokenType.SETBODY, values[0] | {values[1].value: values[3]})
    )),

    # 4
    Rule([TokenType.IF, TokenType.EXPR, TokenType.THEN, TokenType.EXPR], None, Shift({TokenType.ELSE})),

    Rule([TokenType.LET, TokenType.SETBODY, TokenType.IN, TokenType.EXPR], None, Reduce(
        4, lambda values: (TokenType.EXPR, values[3].with_env(values[1]))
    )),
    Rule([TokenType.ID, TokenType.ASSIGN, TokenType.EXPR, TokenType.SEMICOLON], None, Reduce(
        4, lambda values: (TokenType.SETBODY, {values[0].value: values[2]})
    )),

    # 3
    Rule([TokenType.IF, TokenType.EXPR, TokenType.THEN], None, Shift(EXPR_START)),
    Rule([TokenType.LET, TokenType.SETBODY, TokenType.IN], None, Shift(EXPR_START)),
    Rule([TokenType.ID, TokenType.ASSIGN, TokenType.EXPR], None, Shift({TokenType.SEMICOLON})),

    Rule([TokenType.E1, TokenType.OR, TokenType.E1], None, Reduce(
        3, lambda values: (TokenType.E1, LOr(values[0], values[2]))
    )),
    Rule([TokenType.E2, TokenType.AND, TokenType.E2], None, Reduce(
        3, lambda values: (TokenType.E2, LAnd(values[0], values[2]))
    )),
    Rule([TokenType.E3, TokenType.EQ, TokenType.E3], None, Reduce(
        3, lambda values: (TokenType.E3, Eq(values[0], values[2]))
    )),
    Rule([TokenType.E3, TokenType.NEQ, TokenType.E3], None, Reduce(
        3, lambda values: (TokenType.E3, NEq(values[0], values[2]))
    )),
    Rule([TokenType.E3, TokenType.LESS, TokenType.E3], None, Reduce(
        3, lambda values: (TokenType.E3, Less(values[0], values[2]))
    )),
    Rule([TokenType.E3, TokenType.LEQ, TokenType.E3], None, Reduce(
        3, lambda values: (TokenType.E3, LEq(values[0], values[2]))
    )),
    Rule([TokenType.E3, TokenType.MORE, TokenType.E3], None, Reduce(
        3, lambda values: (TokenType.E3, More(values[0], values[2]))
    )),
    Rule([TokenType.E3, TokenType.MEQ, TokenType.E3], None, Reduce(
        3, lambda values: (TokenType.E3, MEq(values[0], values[2]))
    )),
    Rule([TokenType.E5, TokenType.PLUS, TokenType.E5], None, Reduce(
        3, lambda values: (TokenType.E5, Sum(values[0], values[2]))
    )),
    Rule([TokenType.E5, TokenType.MINUS, TokenType.E7], None, Reduce(
        1, lambda values: (TokenType.E6, values[0])
    )),
    Rule([TokenType.E5, TokenType.MINUS, TokenType.E5], None, Reduce(
        3, lambda values: (TokenType.E5, Sub(values[0], values[2]))
    )),
    Rule([TokenType.E6, TokenType.STAR, TokenType.E6], None, Reduce(
        3, lambda values: (TokenType.E6, Mul(values[0], values[2]))
    )),
    Rule([TokenType.E7, TokenType.SLASH, TokenType.E7], None, Reduce(
        3, lambda values: (TokenType.E7, Div(values[0], values[2]))
    )),
    Rule([TokenType.LBR, TokenType.EXPR, TokenType.RBR], None, Reduce(
        3, lambda values: (TokenType.VAL, values[1])
    )),
    Rule([TokenType.ID, TokenType.COLON, TokenType.EXPR], None, Reduce(
        3, lambda values: (TokenType.VAL, Func(values[0].value, values[2]))
    )),

    # 2
    Rule([TokenType.IF, TokenType.EXPR], None, Shift({TokenType.THEN})),
    Rule([TokenType.LET, TokenType.SETBODY], None, Shift({TokenType.ID, TokenType.IN})),
    Rule([TokenType.E1, TokenType.OR], None, Shift(E1_START)),
    Rule([TokenType.E2, TokenType.AND], None, Shift(E2_START)),
    Rule([TokenType.E3, TokenType.EQ], None, Shift(E3_START)),
    Rule([TokenType.E3, TokenType.NEQ], None, Shift(E3_START)),
    Rule([TokenType.E3, TokenType.LESS], None, Shift(E3_START)),
    Rule([TokenType.E3, TokenType.LEQ], None, Shift(E3_START)),
    Rule([TokenType.E3, TokenType.MORE], None, Shift(E3_START)),
    Rule([TokenType.E3, TokenType.MEQ], None, Shift(E3_START)),
    Rule([TokenType.E5, TokenType.PLUS], None, Shift(E5_START)),
    Rule([TokenType.E5, TokenType.MINUS], None, Shift(E5_START)),
    Rule([TokenType.E6, TokenType.STAR], None, Shift(E6_START)),
    Rule([TokenType.E7, TokenType.SLASH], None, Shift(E7_START)),
    Rule([TokenType.LBR, TokenType.EXPR], None, Shift({TokenType.RBR})),
    Rule([TokenType.ID, TokenType.COLON], None, Shift(EXPR_START)),
    Rule([TokenType.ID, TokenType.ASSIGN], None, Shift(EXPR_START)),

    Rule([TokenType.NOT, TokenType.E4], None, Reduce(2, lambda values: (TokenType.E4, Not(values[1])))),
    Rule([TokenType.MINUS, TokenType.E7], None, Reduce(2, lambda values: (TokenType.E7, Neg(values[1])))),
    Rule([TokenType.E8, TokenType.E8], None, Reduce(2, lambda values: (TokenType.E8, App(values[0], values[1])))),

    # 1
    Rule([TokenType.IF], None, Shift(EXPR_START)),
    Rule([TokenType.LET], None, Shift({TokenType.ID})),
    Rule([TokenType.E1], E1_AFTER, Shift()),
    Rule([TokenType.E2], E2_AFTER, Shift()),
    Rule([TokenType.E3], E3_AFTER, Shift()),
    Rule([TokenType.E5], E5_AFTER, Shift()),
    Rule([TokenType.E6], E6_AFTER, Shift()),
    Rule([TokenType.NOT], None, Shift(E4_START)),
    Rule([TokenType.MINUS], None, Shift(E7_START | E5_START)),
    Rule([TokenType.E8], E8_START, Shift()),
    Rule([TokenType.LBR], None, Shift(EXPR_START)),
    Rule([TokenType.ID], {TokenType.COLON, TokenType.ASSIGN}, Shift()),

    Rule([TokenType.E1], None, Reduce(1, lambda values: (TokenType.EXPR, values[0]))),
    Rule([TokenType.E2], None, Reduce(1, lambda values: (TokenType.E1, values[0]))),
    Rule([TokenType.E3], None, Reduce(1, lambda values: (TokenType.E2, values[0]))),
    Rule([TokenType.E4], None, Reduce(1, lambda values: (TokenType.E3, values[0]))),
    Rule([TokenType.E5], None, Reduce(1, lambda values: (TokenType.E4, values[0]))),
    Rule([TokenType.E6], None, Reduce(1, lambda values: (TokenType.E5, values[0]))),
    Rule([TokenType.E7], None, Reduce(1, lambda values: (TokenType.E6, values[0]))),
    Rule([TokenType.E8], None, Reduce(1, lambda values: (TokenType.E7, values[0]))),
    Rule([TokenType.VAL], None, Reduce(1, lambda values: (TokenType.E8, values[0]))),
    Rule([TokenType.NUM], None, Reduce(1, lambda values: (TokenType.VAL, values[0]))),
    Rule([TokenType.ID], None, Reduce(1, lambda values: (TokenType.VAL, values[0]))),
]


def step(tokens: list[TokenType], lookahead: TokenType) -> Shift | Reduce | None:
    for rule in rules:
        if rule.check(tokens, lookahead):
            return rule.action

    return None


def parse(tokens: list[tuple[TokenType, ASTNode]]) -> ASTNode | None:
    if len(tokens) == 0:
        return None

    stack = [tokens.pop(0)]
    lookahead = tokens.pop(0) if len(tokens) > 0 else (TokenType.EOI, None)

    while action := step([t[0] for t in stack], lookahead[0]):
        if isinstance(action, Shift):
            if action.expected and lookahead[0] not in action.expected:
                print(f"expected {action.expected} but found {lookahead}")
                return None

            stack.append(lookahead)
            lookahead = tokens.pop(0) if len(tokens) > 0 else (TokenType.EOI, None)
        else:
            stack, values = stack[:-action.count], stack[-action.count:]
            stack.append(action.func([t[1] for t in values]))

    if len(stack) > 1:
        print("found gabage:")

        for i in stack:
            print(i)
        
    return stack[0][1]
