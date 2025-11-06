"""
Mathematics Problem Solver
Handles algebra, calculus, geometry, and other math problems
"""

import sympy as sp
from sympy import symbols, pi, sqrt, sin, cos, tan, log, exp
from typing import Dict, List, Any, Tuple
from .symbolic_engine import SymbolicEngine


class MathSolver:
    """Rule-based solver for mathematics problems"""

    def __init__(self):
        self.engine = SymbolicEngine()
        self.rules = self._initialize_rules()

    def _initialize_rules(self) -> Dict:
        """Initialize problem-solving rules for different math topics"""
        return {
            'linear_equation': self._solve_linear_equation,
            'quadratic_equation': self._solve_quadratic_equation,
            'polynomial': self._solve_polynomial,
            'system_of_equations': self._solve_system,
            'derivative': self._solve_derivative,
            'integral': self._solve_integral,
            'limit': self._solve_limit,
            'simplify': self._simplify_problem,
            'expand': self._expand_problem,
            'factor': self._factor_problem,
            'trigonometry': self._solve_trigonometry,
            'circle_area': self._circle_area,
            'circle_circumference': self._circle_circumference,
            'rectangle_area': self._rectangle_area,
            'triangle_area': self._triangle_area,
            'pythagorean': self._pythagorean_theorem,
        }

    def solve(self, problem_type: str, **kwargs) -> Dict[str, Any]:
        """
        Solve a math problem based on type and parameters

        Args:
            problem_type: Type of problem to solve
            **kwargs: Problem-specific parameters

        Returns:
            Dictionary containing solution and steps
        """
        if problem_type not in self.rules:
            return {
                'error': f"Unknown problem type: {problem_type}",
                'available_types': list(self.rules.keys())
            }

        try:
            result = self.rules[problem_type](**kwargs)
            return {
                'problem_type': problem_type,
                'solution': result['solution'],
                'steps': result.get('steps', []),
                'explanation': result.get('explanation', '')
            }
        except Exception as e:
            return {
                'error': f"Error solving problem: {str(e)}",
                'problem_type': problem_type
            }

    def _solve_linear_equation(self, equation: str, variable: str = 'x') -> Dict:
        """Solve linear equation of form ax + b = c"""
        x = sp.Symbol(variable)
        expr = self.engine.parse_expression(equation)
        solution = self.engine.solve_equation(expr, x)

        return {
            'solution': solution,
            'steps': [
                f"Original equation: {equation}",
                f"Solving for {variable}",
                f"Solution: {variable} = {solution}"
            ],
            'explanation': 'Linear equation solved by isolating the variable'
        }

    def _solve_quadratic_equation(self, a: float, b: float, c: float) -> Dict:
        """Solve quadratic equation ax^2 + bx + c = 0"""
        x = sp.Symbol('x')
        equation = a * x**2 + b * x + c
        solutions = self.engine.solve_equation(equation, x)

        discriminant = b**2 - 4*a*c

        steps = [
            f"Quadratic equation: {a}x² + {b}x + {c} = 0",
            f"Using quadratic formula: x = (-b ± √(b² - 4ac)) / (2a)",
            f"Discriminant: Δ = {discriminant}",
        ]

        if discriminant > 0:
            steps.append("Two real solutions (Δ > 0)")
        elif discriminant == 0:
            steps.append("One real solution (Δ = 0)")
        else:
            steps.append("Two complex solutions (Δ < 0)")

        steps.append(f"Solutions: {solutions}")

        return {
            'solution': solutions,
            'discriminant': float(discriminant),
            'steps': steps,
            'explanation': 'Quadratic equation solved using the quadratic formula'
        }

    def _solve_polynomial(self, equation: str, variable: str = 'x') -> Dict:
        """Solve polynomial equation"""
        var = sp.Symbol(variable)
        expr = self.engine.parse_expression(equation)
        solutions = self.engine.solve_equation(expr, var)

        return {
            'solution': solutions,
            'steps': [
                f"Polynomial equation: {equation}",
                f"Solving for {variable}",
                f"Solutions: {solutions}"
            ],
            'explanation': 'Polynomial solved using symbolic methods'
        }

    def _solve_system(self, equations: List[str], variables: List[str]) -> Dict:
        """Solve system of equations"""
        vars = [sp.Symbol(v) for v in variables]
        eqs = [self.engine.parse_expression(eq) for eq in equations]
        solution = sp.solve(eqs, vars)

        return {
            'solution': solution,
            'steps': [
                "System of equations:",
                *[f"  {eq}" for eq in equations],
                f"Variables: {variables}",
                f"Solution: {solution}"
            ],
            'explanation': 'System solved using elimination/substitution methods'
        }

    def _solve_derivative(self, expression: str, variable: str = 'x', order: int = 1) -> Dict:
        """Calculate derivative of expression"""
        var = sp.Symbol(variable)
        expr = self.engine.parse_expression(expression)

        result = expr
        steps = [f"Function: f({variable}) = {expression}"]

        for i in range(1, order + 1):
            result = self.engine.differentiate(result, var)
            steps.append(f"Derivative (order {i}): {result}")

        return {
            'solution': result,
            'steps': steps,
            'explanation': f'Calculated {order}-order derivative using differentiation rules'
        }

    def _solve_integral(self, expression: str, variable: str = 'x',
                       lower_bound: float = None, upper_bound: float = None) -> Dict:
        """Calculate integral of expression"""
        var = sp.Symbol(variable)
        expr = self.engine.parse_expression(expression)

        if lower_bound is not None and upper_bound is not None:
            # Definite integral
            result = sp.integrate(expr, (var, lower_bound, upper_bound))
            steps = [
                f"Definite integral: ∫[{lower_bound}, {upper_bound}] {expression} d{variable}",
                f"Result: {result}"
            ]
            explanation = 'Definite integral evaluated using fundamental theorem of calculus'
        else:
            # Indefinite integral
            result = self.engine.integrate_expression(expr, var)
            steps = [
                f"Indefinite integral: ∫ {expression} d{variable}",
                f"Result: {result} + C"
            ]
            explanation = 'Indefinite integral calculated using integration rules'

        return {
            'solution': result,
            'steps': steps,
            'explanation': explanation
        }

    def _solve_limit(self, expression: str, variable: str, point: float) -> Dict:
        """Calculate limit of expression"""
        var = sp.Symbol(variable)
        expr = self.engine.parse_expression(expression)
        result = self.engine.calculate_limit(expr, var, point)

        return {
            'solution': result,
            'steps': [
                f"Limit: lim({variable}→{point}) {expression}",
                f"Result: {result}"
            ],
            'explanation': 'Limit calculated using limit laws and L\'Hôpital\'s rule if needed'
        }

    def _simplify_problem(self, expression: str) -> Dict:
        """Simplify mathematical expression"""
        expr = self.engine.parse_expression(expression)
        result = self.engine.simplify_expression(expr)

        return {
            'solution': result,
            'steps': [
                f"Original: {expression}",
                f"Simplified: {result}"
            ],
            'explanation': 'Expression simplified using algebraic rules'
        }

    def _expand_problem(self, expression: str) -> Dict:
        """Expand mathematical expression"""
        expr = self.engine.parse_expression(expression)
        result = self.engine.expand_expression(expr)

        return {
            'solution': result,
            'steps': [
                f"Original: {expression}",
                f"Expanded: {result}"
            ],
            'explanation': 'Expression expanded using distributive property'
        }

    def _factor_problem(self, expression: str) -> Dict:
        """Factor mathematical expression"""
        expr = self.engine.parse_expression(expression)
        result = self.engine.factor_expression(expr)

        return {
            'solution': result,
            'steps': [
                f"Original: {expression}",
                f"Factored: {result}"
            ],
            'explanation': 'Expression factored by finding common factors'
        }

    def _solve_trigonometry(self, expression: str, variable: str = 'x') -> Dict:
        """Solve trigonometric equation"""
        var = sp.Symbol(variable)
        expr = self.engine.parse_expression(expression)
        solutions = self.engine.solve_equation(expr, var)

        return {
            'solution': solutions,
            'steps': [
                f"Trigonometric equation: {expression}",
                f"Solutions: {solutions}"
            ],
            'explanation': 'Trigonometric equation solved using identities and inverse functions'
        }

    # Geometry problems
    def _circle_area(self, radius: float) -> Dict:
        """Calculate circle area"""
        area = float(pi * radius**2)
        return {
            'solution': area,
            'steps': [
                f"Formula: A = πr²",
                f"Given: r = {radius}",
                f"Area: A = π × {radius}² = {area:.4f}"
            ],
            'explanation': 'Circle area calculated using A = πr²'
        }

    def _circle_circumference(self, radius: float) -> Dict:
        """Calculate circle circumference"""
        circumference = float(2 * pi * radius)
        return {
            'solution': circumference,
            'steps': [
                f"Formula: C = 2πr",
                f"Given: r = {radius}",
                f"Circumference: C = 2π × {radius} = {circumference:.4f}"
            ],
            'explanation': 'Circle circumference calculated using C = 2πr'
        }

    def _rectangle_area(self, length: float, width: float) -> Dict:
        """Calculate rectangle area"""
        area = length * width
        return {
            'solution': area,
            'steps': [
                f"Formula: A = l × w",
                f"Given: l = {length}, w = {width}",
                f"Area: A = {length} × {width} = {area}"
            ],
            'explanation': 'Rectangle area calculated using A = length × width'
        }

    def _triangle_area(self, base: float, height: float) -> Dict:
        """Calculate triangle area"""
        area = 0.5 * base * height
        return {
            'solution': area,
            'steps': [
                f"Formula: A = ½ × b × h",
                f"Given: b = {base}, h = {height}",
                f"Area: A = ½ × {base} × {height} = {area}"
            ],
            'explanation': 'Triangle area calculated using A = ½ × base × height'
        }

    def _pythagorean_theorem(self, a: float = None, b: float = None, c: float = None) -> Dict:
        """
        Apply Pythagorean theorem: a² + b² = c²
        Provide any two sides to find the third
        """
        if sum(x is not None for x in [a, b, c]) != 2:
            raise ValueError("Must provide exactly 2 sides")

        if c is None:
            # Find hypotenuse
            c = float(sqrt(a**2 + b**2))
            return {
                'solution': c,
                'steps': [
                    f"Pythagorean theorem: a² + b² = c²",
                    f"Given: a = {a}, b = {b}",
                    f"c² = {a}² + {b}² = {a**2 + b**2}",
                    f"c = √{a**2 + b**2} = {c:.4f}"
                ],
                'explanation': 'Hypotenuse calculated using Pythagorean theorem'
            }
        elif a is None:
            # Find side a
            a = float(sqrt(c**2 - b**2))
            return {
                'solution': a,
                'steps': [
                    f"Pythagorean theorem: a² + b² = c²",
                    f"Given: b = {b}, c = {c}",
                    f"a² = c² - b² = {c**2 - b**2}",
                    f"a = √{c**2 - b**2} = {a:.4f}"
                ],
                'explanation': 'Side calculated using Pythagorean theorem'
            }
        else:
            # Find side b
            b = float(sqrt(c**2 - a**2))
            return {
                'solution': b,
                'steps': [
                    f"Pythagorean theorem: a² + b² = c²",
                    f"Given: a = {a}, c = {c}",
                    f"b² = c² - a² = {c**2 - a**2}",
                    f"b = √{c**2 - a**2} = {b:.4f}"
                ],
                'explanation': 'Side calculated using Pythagorean theorem'
            }
