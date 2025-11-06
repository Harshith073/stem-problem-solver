"""
Symbolic Computation Engine
Core engine for symbolic mathematics and equation solving
"""

import sympy as sp
from sympy import symbols, solve, simplify, expand, factor, diff, integrate, limit
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
from typing import Dict, List, Union, Any


class SymbolicEngine:
    """Core symbolic computation engine using SymPy"""

    def __init__(self):
        self.transformations = standard_transformations + (implicit_multiplication_application,)
        self.variables = {}

    def parse_expression(self, expr_str: str) -> sp.Expr:
        """
        Parse a string expression into a SymPy expression

        Args:
            expr_str: String representation of mathematical expression

        Returns:
            SymPy expression object
        """
        try:
            return parse_expr(expr_str, transformations=self.transformations)
        except Exception as e:
            raise ValueError(f"Could not parse expression '{expr_str}': {e}")

    def solve_equation(self, equation: Union[str, sp.Expr], variable: Union[str, sp.Symbol] = None) -> List:
        """
        Solve an equation for a variable

        Args:
            equation: Equation to solve (string or SymPy expression)
            variable: Variable to solve for (if None, solves for all variables)

        Returns:
            List of solutions
        """
        if isinstance(equation, str):
            equation = self.parse_expression(equation)

        if variable is None:
            # Get all free symbols in the equation
            free_vars = equation.free_symbols
            if len(free_vars) == 0:
                return []
            variable = list(free_vars)[0]
        elif isinstance(variable, str):
            variable = sp.Symbol(variable)

        solutions = solve(equation, variable)
        return solutions

    def simplify_expression(self, expr: Union[str, sp.Expr]) -> sp.Expr:
        """Simplify a mathematical expression"""
        if isinstance(expr, str):
            expr = self.parse_expression(expr)
        return simplify(expr)

    def expand_expression(self, expr: Union[str, sp.Expr]) -> sp.Expr:
        """Expand a mathematical expression"""
        if isinstance(expr, str):
            expr = self.parse_expression(expr)
        return expand(expr)

    def factor_expression(self, expr: Union[str, sp.Expr]) -> sp.Expr:
        """Factor a mathematical expression"""
        if isinstance(expr, str):
            expr = self.parse_expression(expr)
        return factor(expr)

    def differentiate(self, expr: Union[str, sp.Expr], variable: Union[str, sp.Symbol]) -> sp.Expr:
        """Calculate derivative of expression with respect to variable"""
        if isinstance(expr, str):
            expr = self.parse_expression(expr)
        if isinstance(variable, str):
            variable = sp.Symbol(variable)
        return diff(expr, variable)

    def integrate_expression(self, expr: Union[str, sp.Expr], variable: Union[str, sp.Symbol]) -> sp.Expr:
        """Calculate integral of expression with respect to variable"""
        if isinstance(expr, str):
            expr = self.parse_expression(expr)
        if isinstance(variable, str):
            variable = sp.Symbol(variable)
        return integrate(expr, variable)

    def calculate_limit(self, expr: Union[str, sp.Expr], variable: Union[str, sp.Symbol],
                       point: float) -> sp.Expr:
        """Calculate limit of expression as variable approaches point"""
        if isinstance(expr, str):
            expr = self.parse_expression(expr)
        if isinstance(variable, str):
            variable = sp.Symbol(variable)
        return limit(expr, variable, point)

    def substitute(self, expr: Union[str, sp.Expr], substitutions: Dict) -> sp.Expr:
        """
        Substitute values into an expression

        Args:
            expr: Expression to substitute into
            substitutions: Dictionary mapping variables to values

        Returns:
            Expression with substitutions applied
        """
        if isinstance(expr, str):
            expr = self.parse_expression(expr)

        # Convert string keys to symbols
        subs_dict = {}
        for key, value in substitutions.items():
            if isinstance(key, str):
                key = sp.Symbol(key)
            subs_dict[key] = value

        return expr.subs(subs_dict)

    def evaluate_numeric(self, expr: Union[str, sp.Expr], substitutions: Dict = None) -> float:
        """
        Evaluate expression numerically

        Args:
            expr: Expression to evaluate
            substitutions: Optional dictionary of variable values

        Returns:
            Numeric result
        """
        if isinstance(expr, str):
            expr = self.parse_expression(expr)

        if substitutions:
            expr = self.substitute(expr, substitutions)

        return float(expr.evalf())
