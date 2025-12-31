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
    LESS = 10,
    LEQ = 11,
    MORE = 12,
    MEQ = 13,
    IF = 14,
    THEN = 15,
    ELSE = 16,
    LET = 17,
    IN = 18,
    OR = 19,
    AND = 20,
    NOT = 21,
    PLUS = 22,
    MINUS = 23,
    STAR = 24,
    SLASH = 25,
    EXPR = 26,
    E1 = 27,
    E2 = 28,
    E3 = 29,
    E4 = 30,
    E5 = 31,
    E6 = 32,
    E7 = 33,
    E8 = 34,
    VAL = 35,
    SETBODY = 36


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
