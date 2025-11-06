"""
STEM Problem Solver - A rule-based educational solver for math, physics, and chemistry
"""

from .solver import STEMSolver
from .math_solver import MathSolver
from .physics_solver import PhysicsSolver
from .chemistry_solver import ChemistrySolver

__version__ = "1.0.0"
__all__ = ["STEMSolver", "MathSolver", "PhysicsSolver", "ChemistrySolver"]
