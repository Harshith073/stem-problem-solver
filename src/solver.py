"""
Main STEM Solver Interface
Unified interface for math, physics, and chemistry problem solving
"""

from typing import Dict, Any, List
from .math_solver import MathSolver
from .physics_solver import PhysicsSolver
from .chemistry_solver import ChemistrySolver


class STEMSolver:
    """
    Unified educational solver for STEM problems
    Provides access to math, physics, and chemistry solvers
    """

    def __init__(self):
        self.math = MathSolver()
        self.physics = PhysicsSolver()
        self.chemistry = ChemistrySolver()

    def solve(self, domain: str, problem_type: str, **kwargs) -> Dict[str, Any]:
        """
        Solve a STEM problem

        Args:
            domain: Subject domain ('math', 'physics', or 'chemistry')
            problem_type: Specific type of problem to solve
            **kwargs: Problem-specific parameters

        Returns:
            Dictionary containing solution, steps, and explanation

        Example:
            >>> solver = STEMSolver()
            >>> result = solver.solve('math', 'quadratic_equation', a=1, b=-5, c=6)
            >>> print(result['solution'])
            [2, 3]
        """
        domain = domain.lower()

        if domain == 'math' or domain == 'mathematics':
            return self.math.solve(problem_type, **kwargs)
        elif domain == 'physics':
            return self.physics.solve(problem_type, **kwargs)
        elif domain == 'chemistry' or domain == 'chem':
            return self.chemistry.solve(problem_type, **kwargs)
        else:
            return {
                'error': f"Unknown domain: {domain}",
                'available_domains': ['math', 'physics', 'chemistry']
            }

    def get_available_problems(self, domain: str = None) -> Dict[str, List[str]]:
        """
        Get list of available problem types

        Args:
            domain: Optional domain to filter by

        Returns:
            Dictionary mapping domains to available problem types
        """
        available = {
            'math': list(self.math.rules.keys()),
            'physics': list(self.physics.rules.keys()),
            'chemistry': list(self.chemistry.rules.keys())
        }

        if domain:
            domain = domain.lower()
            if domain in available:
                return {domain: available[domain]}
            else:
                return {'error': f"Unknown domain: {domain}"}

        return available

    def solve_math(self, problem_type: str, **kwargs) -> Dict[str, Any]:
        """Convenience method for solving math problems"""
        return self.math.solve(problem_type, **kwargs)

    def solve_physics(self, problem_type: str, **kwargs) -> Dict[str, Any]:
        """Convenience method for solving physics problems"""
        return self.physics.solve(problem_type, **kwargs)

    def solve_chemistry(self, problem_type: str, **kwargs) -> Dict[str, Any]:
        """Convenience method for solving chemistry problems"""
        return self.chemistry.solve(problem_type, **kwargs)

    def format_solution(self, result: Dict[str, Any], verbose: bool = True) -> str:
        """
        Format solution result as readable text

        Args:
            result: Result dictionary from solve()
            verbose: Include steps and explanation

        Returns:
            Formatted solution string
        """
        if 'error' in result:
            return f"ERROR: {result['error']}"

        output = []

        # Problem type
        if 'problem_type' in result:
            output.append(f"Problem Type: {result['problem_type']}")
            output.append("-" * 50)

        # Solution
        solution = result.get('solution')
        units = result.get('units', '')

        output.append(f"Solution: {solution} {units}".strip())

        # Steps (if verbose)
        if verbose and 'steps' in result and result['steps']:
            output.append("\nSteps:")
            for i, step in enumerate(result['steps'], 1):
                output.append(f"  {i}. {step}")

        # Explanation (if verbose)
        if verbose and 'explanation' in result:
            output.append(f"\nExplanation: {result['explanation']}")

        return "\n".join(output)

    def interactive_help(self) -> str:
        """Display help information about using the solver"""
        help_text = """
STEM Problem Solver - Help
==========================

This solver can handle problems in three domains:
- Mathematics (math)
- Physics
- Chemistry

Usage:
------
solver = STEMSolver()

# Solve a problem
result = solver.solve(domain, problem_type, **parameters)

# Or use convenience methods
result = solver.solve_math(problem_type, **parameters)
result = solver.solve_physics(problem_type, **parameters)
result = solver.solve_chemistry(problem_type, **parameters)

# Get available problem types
available = solver.get_available_problems()
available_math = solver.get_available_problems('math')

# Format solution for display
formatted = solver.format_solution(result)
print(formatted)

Example - Quadratic Equation:
-----------------------------
result = solver.solve('math', 'quadratic_equation', a=1, b=-5, c=6)
print(solver.format_solution(result))

Example - Physics Force:
-----------------------
result = solver.solve('physics', 'force', mass=10, acceleration=9.8)
print(solver.format_solution(result))

Example - Chemistry Molarity:
----------------------------
result = solver.solve('chemistry', 'molarity', moles=2.5, volume_L=0.5)
print(solver.format_solution(result))

For a complete list of problem types, call:
solver.get_available_problems()
"""
        return help_text


def demo():
    """Demonstration of the STEM solver capabilities"""
    solver = STEMSolver()

    print("=" * 70)
    print("STEM Problem Solver - Demonstration")
    print("=" * 70)

    # Math example
    print("\n1. MATHEMATICS - Quadratic Equation")
    print("-" * 70)
    result = solver.solve('math', 'quadratic_equation', a=1, b=-5, c=6)
    print(solver.format_solution(result))

    # Physics example
    print("\n\n2. PHYSICS - Projectile Motion")
    print("-" * 70)
    result = solver.solve('physics', 'projectile_motion',
                         initial_velocity=20, angle_degrees=45)
    print(solver.format_solution(result))

    # Chemistry example
    print("\n\n3. CHEMISTRY - Molarity Calculation")
    print("-" * 70)
    result = solver.solve('chemistry', 'molarity', moles=2.5, volume_L=0.5)
    print(solver.format_solution(result))

    # Show available problems
    print("\n\n4. AVAILABLE PROBLEM TYPES")
    print("-" * 70)
    available = solver.get_available_problems()
    for domain, problems in available.items():
        print(f"\n{domain.upper()}: {len(problems)} problem types")
        print(f"  {', '.join(problems[:5])}...")


if __name__ == '__main__':
    demo()
