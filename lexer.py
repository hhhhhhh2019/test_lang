#!/usr/bin/env python3


from enum import Enum
from myast import *
import re
from string import digits


class TokenType(Enum):
    EOI = 1,
    NUM = 2,
    ID = 3,
    LBR = 4,
    RBR = 5,
    COLON = 6,
    SEMICOLON = 7,
    ASSIGN = 8,
    EQ = 9,
    NEQ = 10,
    LESS = 11,
    LEQ = 12,
    MORE = 13,
    MEQ = 14,
    IF = 15,
    THEN = 16,
    ELSE = 17,
    LET = 18,
    IN = 19,
    OR = 20,
    AND = 21,
    NOT = 22,
    PLUS = 23,
    MINUS = 24,
    STAR = 25,
    SLASH = 26,
    EXPR = 27,
    E1 = 28,
    E2 = 29,
    E3 = 30,
    E4 = 31,
    E5 = 32,
    E6 = 33,
    E7 = 34,
    E8 = 35,
    VAL = 36,
    SETBODY = 37


    def __repr__(self):
        return self.name


def lexer(inp: str) -> list[tuple[TokenType, ASTNode | None]]:
    inp = re.findall(r"(==|!=|!|\"|#|\$|%|&|'|\(|\)|\*|\+|,|-|\.|/|:|;|<|=|>|\?|@|\[|\\|\]|\^|_|`|{|\||}|~|\d+|\w+)", inp)

    def process(tok: str) -> tuple[TokenType, ASTNode | None]:
        match tok:
            case '(':
                return (TokenType.LBR, None)
            case ')':
                return (TokenType.RBR, None)
            case ':':
                return (TokenType.COLON, None)
            case ';':
                return (TokenType.SEMICOLON, None)
            case '=':
                return (TokenType.ASSIGN, None)
            case '==':
                return (TokenType.EQ, None)
            case '!=':
                return (TokenType.NEQ, None)
            case '<':
                return (TokenType.LESS, None)
            case '<=':
                return (TokenType.LEQ, None)
            case '>':
                return (TokenType.MORE, None)
            case '>=':
                return (TokenType.MEQ, None)
            case 'if':
                return (TokenType.IF, None)
            case 'then':
                return (TokenType.THEN, None)
            case 'else':
                return (TokenType.ELSE, None)
            case 'let':
                return (TokenType.LET, None)
            case 'in':
                return (TokenType.IN, None)
            case 'or':
                return (TokenType.OR, None)
            case 'and':
                return (TokenType.AND, None)
            case 'not':
                return (TokenType.NOT, None)
            case '+':
                return (TokenType.PLUS, None)
            case '-':
                return (TokenType.MINUS, None)
            case '*':
                return (TokenType.STAR, None)
            case '/':
                return (TokenType.SLASH, None)

        if all(map(lambda x: x in digits, tok)):
            return (TokenType.NUM, Number(int(tok)))
        else:
            return (TokenType.ID, Id(tok))
            
    return [process(tok) for tok in inp]
