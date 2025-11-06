"""
Mathematics Problem Examples
Demonstrates various math problem types that can be solved
"""

import sys
sys.path.insert(0, '/home/user/stem-problem-solver')

from src.solver import STEMSolver


def run_examples():
    solver = STEMSolver()

    print("=" * 70)
    print("MATHEMATICS EXAMPLES")
    print("=" * 70)

    # Example 1: Linear Equation
    print("\n1. Linear Equation: 2x + 5 = 13")
    print("-" * 70)
    result = solver.solve_math('linear_equation', equation='2*x + 5 - 13', variable='x')
    print(solver.format_solution(result))

    # Example 2: Quadratic Equation
    print("\n\n2. Quadratic Equation: x² - 5x + 6 = 0")
    print("-" * 70)
    result = solver.solve_math('quadratic_equation', a=1, b=-5, c=6)
    print(solver.format_solution(result))

    # Example 3: System of Equations
    print("\n\n3. System of Equations")
    print("-" * 70)
    result = solver.solve_math('system_of_equations',
                              equations=['x + y - 5', '2*x - y - 1'],
                              variables=['x', 'y'])
    print(solver.format_solution(result))

    # Example 4: Derivative
    print("\n\n4. Derivative: d/dx(x³ + 2x² - 5x + 1)")
    print("-" * 70)
    result = solver.solve_math('derivative', expression='x**3 + 2*x**2 - 5*x + 1', variable='x')
    print(solver.format_solution(result))

    # Example 5: Integral
    print("\n\n5. Definite Integral: ∫[0,2] x² dx")
    print("-" * 70)
    result = solver.solve_math('integral', expression='x**2', variable='x',
                              lower_bound=0, upper_bound=2)
    print(solver.format_solution(result))

    # Example 6: Limit
    print("\n\n6. Limit: lim(x→0) (sin(x)/x)")
    print("-" * 70)
    result = solver.solve_math('limit', expression='sin(x)/x', variable='x', point=0)
    print(solver.format_solution(result))

    # Example 7: Simplify Expression
    print("\n\n7. Simplify: (x² - 4)/(x - 2)")
    print("-" * 70)
    result = solver.solve_math('simplify', expression='(x**2 - 4)/(x - 2)')
    print(solver.format_solution(result))

    # Example 8: Expand Expression
    print("\n\n8. Expand: (x + 3)(x - 2)")
    print("-" * 70)
    result = solver.solve_math('expand', expression='(x + 3)*(x - 2)')
    print(solver.format_solution(result))

    # Example 9: Factor Expression
    print("\n\n9. Factor: x² + 5x + 6")
    print("-" * 70)
    result = solver.solve_math('factor', expression='x**2 + 5*x + 6')
    print(solver.format_solution(result))

    # Example 10: Circle Area
    print("\n\n10. Geometry: Circle Area (radius = 5)")
    print("-" * 70)
    result = solver.solve_math('circle_area', radius=5)
    print(solver.format_solution(result))

    # Example 11: Pythagorean Theorem
    print("\n\n11. Pythagorean Theorem: Find hypotenuse (a=3, b=4)")
    print("-" * 70)
    result = solver.solve_math('pythagorean', a=3, b=4)
    print(solver.format_solution(result))

    # Example 12: Triangle Area
    print("\n\n12. Triangle Area (base=10, height=6)")
    print("-" * 70)
    result = solver.solve_math('triangle_area', base=10, height=6)
    print(solver.format_solution(result))

    # Example 13: Trigonometry
    print("\n\n13. Solve Trigonometric Equation: sin(x) = 0.5")
    print("-" * 70)
    result = solver.solve_math('trigonometry', expression='sin(x) - 0.5', variable='x')
    print(solver.format_solution(result))


if __name__ == '__main__':
    run_examples()
