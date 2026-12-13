from z3 import *


solver = Solver()

instructions: dict[str, list[dict]] = {}
locationMap: dict[str, tuple[int,int]] = {}

for line in open("./inputs/day_07.txt").readlines():
    match line.strip().split():
        case (a, 'is', p, 'from', b):
            (x,y) = map(int, p.split(','))
            solver.add(
                Real(f'x_{a}') == x + Real(f'x_{b}'),
                Real(f'y_{a}') == y + Real(f'y_{b}')
            )
        case (k, 'is', 'between', a, 'and', b):
            solver.add(
                2 * Real(f'x_{k}') == Real(f'x_{a}') + Real(f'x_{b}'),
                2 * Real(f'y_{k}') == Real(f'y_{a}') + Real(f'y_{b}') 
            )
        case (k, 'is', 'at', p):
            (x,y) = map(int, p.split(','))
            solver.add(
                Real(f'x_{k}') == x,
                Real(f'y_{k}') == y
            )



if solver.check() == sat:
    model = solver.model()
    print(f"p1: {model[Real('x_SHOVEL')]},{model[Real("y_SHOVEL")]}")
    print(f"p2: {model[Real('x_X')]},{model[Real('y_X')]}")
else:
    print("no solve")  