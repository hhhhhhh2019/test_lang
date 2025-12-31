#!/usr/bin/env python3


from myast import *
from functools import singledispatch


def evaluable(node: ASTNode) -> bool:
    return not ((isinstance(node, ValueNode) and not isinstance(node, Id)) or isinstance(node, Func))


@singledispatch
def eval(node: ASTNode) -> ASTNode:
    raise NotImplementedError(f"eval is unimplemented for {type(node)}")


@eval.register(ValueNode)
@eval.register(Func)
def _(node: ValueNode | Func) -> ASTNode:
    return node


@eval.register(Id)
def _(node: Id) -> ASTNode:
    return node.env[node.value].with_env(node.env)


@eval.register(App)
def _(node: App) -> ASTNode:
    if evaluable(node.lhs):
        node.lhs = eval(node.lhs.with_env(node.env))
        return node

    if isinstance(node.lhs, Func):
        func = node.lhs
        arg = node.rhs
        return func.body.with_env(node.env | func.env | {func.arg: arg.with_env(node.env)})

    raise TypeError(f"application is not defined for {type(node.lhs)}")


@eval.register(Cond)
def _(node: Cond) -> ASTNode:
    if evaluable(node.fst):
        node.fst = eval(node.fst.with_env(node.env))
        return node

    if not isinstance(node.fst, Bool) or node.fst.value == False:
        return node.trd.with_env(node.env)

    return node.snd.with_env(node.env)


@eval.register(Sum)
def _(node: Sum) -> ASTNode:
    if evaluable(node.lhs) or evaluable(node.rhs):
        node.lhs = eval(node.lhs.with_env(node.env))
        node.rhs = eval(node.rhs.with_env(node.env))
        return node

    if isinstance(node.lhs, Number) and isinstance(node.rhs, Number):
        return Number(node.lhs.value + node.rhs.value)

    raise TypeError(f"operation + is not defined for {type(node.lhs)} and {type(node.rhs)}")


@eval.register(Sub)
def _(node: Sub) -> ASTNode:
    if evaluable(node.lhs) or evaluable(node.rhs):
        node.lhs = eval(node.lhs.with_env(node.env))
        node.rhs = eval(node.rhs.with_env(node.env))
        return node

    if isinstance(node.lhs, Number) and isinstance(node.rhs, Number):
        return Number(node.lhs.value - node.rhs.value)

    raise TypeError(f"operation - is not defined for {type(node.lhs)} and {type(node.rhs)}")


@eval.register(Eq)
def _(node: Eq) -> ASTNode:
    if evaluable(node.lhs) or evaluable(node.rhs):
        node.lhs = eval(node.lhs.with_env(node.env))
        node.rhs = eval(node.rhs.with_env(node.env))
        return node

    if isinstance(node.lhs, ValueNode) and isinstance(node.rhs, ValueNode):
        return Bool(node.lhs.value == node.rhs.value)

    raise TypeError(f"operation == is not defined for {type(node.lhs)} and {type(node.rhs)}")
