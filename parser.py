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


rules = []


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

    while action := step([t[0] for t in tokens], lookahead[0]):
        if isinstance(action, Shift):
            if action.expected and lookahead[0] not in action.expected:
                print(f"expected {action.expected} but found {lookahead}")
                return None

            stack.append(lookahead)
            lookahead = tokens.pop(0) if len(tokens) > 0 else (TokenType.EOI, None)
        else:
            stack, values = stack[:action.count], stack[-action.count:]
            stack.append(action.func([t[1] for t in values]))

    if len(stack) > 1:
        print("found gabage:")

        for i in stack:
            print(i)
        
    return stack[0][1]
