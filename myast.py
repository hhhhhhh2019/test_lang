#!/usr/bin/env python3


from dataclasses import dataclass
from typing import Self
from copy import deepcopy

INDENT = '  '


@dataclass(init=False)
class ASTNode:
    env: dict[str, Self]

    def __init__(self):
        self.env = {}

    def name(self) -> str:
        return "ASTNode"

    def with_env(self, env) -> Self:
        # self.env = env | self.env
        # return self
        new = deepcopy(self)
        new.env = env | self.env
        return new

    def __str__(self):
        return self.name()


@dataclass(init=False)
class ValueNode(ASTNode):
    value: object

    def __init__(self, value):
        super().__init__()
        self.value = value

    def name(self) -> str:
        return "value"

    def __str__(self):
        return f"{self.name()}: {repr(self.value)}"


@dataclass(init=False)
class UnNode(ASTNode):
    child: ASTNode

    def __init__(self, child: ASTNode):
        super().__init__()
        self.child = child

    def name(self) -> str:
        return "unary"

    def __str__(self):
        child = INDENT + INDENT.join(str(self.child).splitlines(True))
        return f"{self.name()}:\n{child}"


@dataclass(init=False)
class BinNode(ASTNode):
    lhs: ASTNode
    rhs: ASTNode

    def __init__(self, lhs: ASTNode, rhs: ASTNode):
        super().__init__()
        self.lhs = lhs
        self.rhs = rhs

    def name(self):
        return "binary"

    def __str__(self):
        lhs = INDENT + INDENT.join(str(self.lhs).splitlines(True))
        rhs = INDENT + INDENT.join(str(self.rhs).splitlines(True))
        return f"{self.name()}:\n{lhs}\n{rhs}"


@dataclass(init=False)
class TriNode(ASTNode):
    fst: ASTNode
    snd: ASTNode
    trd: ASTNode

    def __init__(self, fst: ASTNode, snd: ASTNode, trd: ASTNode):
        super().__init__()
        self.fst = fst
        self.snd = snd
        self.trd = trd

    def name(self):
        return "trinary"

    def __str__(self):
        fst = INDENT + INDENT.join(str(self.fst).splitlines(True))
        snd = INDENT + INDENT.join(str(self.snd).splitlines(True))
        trd = INDENT + INDENT.join(str(self.trd).splitlines(True))
        return f"{self.name()}:\n{fst}\n{snd}\n{trd}"

    def __repr__(self):
        return f"{self.name} {{ {repr(self.fst)}; {repr(self.snd)}; {repr(self.trd)} }}"


@dataclass(init=False)
class Number(ValueNode):
    value: float

    def __str__(self):
        return f"num: {self.value}"

    def __repr__(self):
        return f"num: {repr(self.value)}"


@dataclass(init=False)
class Bool(ValueNode):
    value: bool

    def __str__(self):
        return f"bool: {self.value}"

    def __repr__(self):
        return f"bool: {repr(self.value)}"


@dataclass(init=False)
class Id(ValueNode):
    value: str

    def __str__(self):
        return f"id: {self.value}"

    def __repr__(self):
        return f"id: {repr(self.value)}"


@dataclass(init=False)
class Func(ASTNode):
    def __init__(self, arg: str, body: ASTNode):
        super().__init__()
        self.arg = arg
        self.body = body

    def name(self) -> str:
        return "function"

    def __str__(self):
        lhs = INDENT + INDENT.join(str(self.arg).splitlines(True))
        rhs = INDENT + INDENT.join(str(self.body).splitlines(True))
        return f"{self.name()}:\n{lhs}\n{rhs}"


@dataclass(init=False)
class Neg(UnNode):
    def name(self) -> str:
        return "neg"


@dataclass(init=False)
class Not(UnNode):
    def name(self) -> str:
        return "not"


@dataclass(init=False)
class Sum(BinNode):
    def name(self) -> str:
        return "+"


@dataclass(init=False)
class Sub(BinNode):
    def name(self) -> str:
        return "-"


@dataclass(init=False)
class Mul(BinNode):
    def name(self) -> str:
        return "*"


@dataclass(init=False)
class Div(BinNode):
    def name(self) -> str:
        return "/"


@dataclass(init=False)
class LOr(BinNode):
    def name(self) -> str:
        return "lor"


@dataclass(init=False)
class LAnd(BinNode):
    def name(self) -> str:
        return "land"


@dataclass(init=False)
class Eq(BinNode):
    def name(self) -> str:
        return "=="


@dataclass(init=False)
class NEq(BinNode):
    def name(self) -> str:
        return "!="


@dataclass(init=False)
class Less(BinNode):
    def name(self) -> str:
        return "<"


@dataclass(init=False)
class LEq(BinNode):
    def name(self) -> str:
        return "<="


@dataclass(init=False)
class More(BinNode):
    def name(self) -> str:
        return "<"


@dataclass(init=False)
class MEq(BinNode):
    def name(self) -> str:
        return ">="


@dataclass(init=False)
class App(BinNode):
    def name(self) -> str:
        return "application"


@dataclass(init=False)
class Cond(TriNode):
    def name(self) -> str:
        return "condition"
