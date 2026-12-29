import numpy as np
import scipy.integrate as itg

SIGMA = 10
RHO = 28
BETA = 8 / 3

P0 = [0, 1, 0]
T0 = 0
T1 = 1000
STEP_SIZE = 0.01


def step(t, p):
    [x, y, z] = p
    return np.array([SIGMA * (y - x), x * (RHO - z) - y, x * y - BETA * z])


def main():
    solver = itg.RK45(step, T0, [0, 1, 0], T1, max_step=STEP_SIZE)
    steps = []
    while solver.t < T1:
        solver.step()
        steps.append(step(solver.t, solver.y) * solver.step_size)
    print(STEP_SIZE, np.linalg.norm(steps))


if __name__ == "__main__":
    main()
