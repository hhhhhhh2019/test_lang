from myast import *
from eval_lazy import evaluable, eval


root = App(
    App(
        Id('f'),
        Number(0)
    ),
    Number(10)
).with_env({
    'f':
    Func(
        'a',
        Func(
            'x',
            Cond(
                Eq(Id('x'), Number(0)),
                Id('a'),
                App(
                    App(
                        Id('f'),
                        Sum(
                            Id('a'),
                            Id('x')
                        )
                    ),
                    Sub(
                        Id('x'),
                        Number(1)
                    )
                )
            )
        )
    )
})

print(repr(root))
iter = 0

while evaluable(root):
    print()
    root = eval(root)
    print(root)
    # print(repr(root))
    iter += 1
