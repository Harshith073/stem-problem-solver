# STEM Problem Solver

A comprehensive rule-based educational solver for mathematics, physics, and chemistry problems using symbolic computation and predefined rules.

## Features

- **Mathematics Solver**: Algebra, calculus, geometry, trigonometry
- **Physics Solver**: Mechanics, electricity, waves, thermodynamics
- **Chemistry Solver**: Stoichiometry, gas laws, solutions, equilibrium
- **Symbolic Computation**: Built on SymPy for accurate symbolic mathematics
- **Step-by-Step Solutions**: Detailed explanations for educational purposes
- **Easy-to-Use API**: Simple interface for all problem types

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd stem-problem-solver
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Quick Start

```python
from src.solver import STEMSolver

# Create solver instance
solver = STEMSolver()

# Solve a quadratic equation
result = solver.solve('math', 'quadratic_equation', a=1, b=-5, c=6)
print(solver.format_solution(result))

# Calculate projectile motion
result = solver.solve('physics', 'projectile_motion',
                      initial_velocity=20, angle_degrees=45)
print(solver.format_solution(result))

# Calculate molarity
result = solver.solve('chemistry', 'molarity', moles=2.5, volume_L=0.5)
print(solver.format_solution(result))
```

## Usage

### Mathematics Problems

The math solver supports various problem types:

#### Algebra
```python
# Linear equation: 2x + 5 = 13
solver.solve_math('linear_equation', equation='2*x + 5 - 13', variable='x')

# Quadratic equation: ax² + bx + c = 0
solver.solve_math('quadratic_equation', a=1, b=-5, c=6)

# System of equations
solver.solve_math('system_of_equations',
                  equations=['x + y - 5', '2*x - y - 1'],
                  variables=['x', 'y'])

# Simplify expression
solver.solve_math('simplify', expression='(x**2 - 4)/(x - 2)')

# Expand expression
solver.solve_math('expand', expression='(x + 3)*(x - 2)')

# Factor expression
solver.solve_math('factor', expression='x**2 + 5*x + 6')
```

#### Calculus
```python
# Derivative
solver.solve_math('derivative', expression='x**3 + 2*x**2 - 5*x + 1',
                  variable='x', order=1)

# Integral (indefinite)
solver.solve_math('integral', expression='x**2', variable='x')

# Integral (definite)
solver.solve_math('integral', expression='x**2', variable='x',
                  lower_bound=0, upper_bound=2)

# Limit
solver.solve_math('limit', expression='sin(x)/x', variable='x', point=0)
```

#### Geometry
```python
# Circle area
solver.solve_math('circle_area', radius=5)

# Circle circumference
solver.solve_math('circle_circumference', radius=5)

# Rectangle area
solver.solve_math('rectangle_area', length=10, width=5)

# Triangle area
solver.solve_math('triangle_area', base=10, height=6)

# Pythagorean theorem
solver.solve_math('pythagorean', a=3, b=4)  # Find hypotenuse
```

#### Trigonometry
```python
# Solve trigonometric equations
solver.solve_math('trigonometry', expression='sin(x) - 0.5', variable='x')
```

### Physics Problems

The physics solver handles various domains:

#### Kinematics
```python
# Velocity
solver.solve_physics('velocity', displacement=100, time=10)
solver.solve_physics('velocity', initial_velocity=5, acceleration=2, time=3)

# Acceleration
solver.solve_physics('acceleration', initial_velocity=5,
                     final_velocity=15, time=2)

# Displacement
solver.solve_physics('displacement', initial_velocity=10,
                     time=5, acceleration=2)

# Projectile motion
solver.solve_physics('projectile_motion', initial_velocity=25,
                     angle_degrees=30)
```

#### Dynamics
```python
# Force (Newton's second law)
solver.solve_physics('force', mass=50, acceleration=3)

# Momentum
solver.solve_physics('momentum', mass=10, velocity=15)

# Impulse
solver.solve_physics('impulse', force=100, time=0.5)

# Work
solver.solve_physics('work', force=100, displacement=5, angle_degrees=0)

# Kinetic energy
solver.solve_physics('kinetic_energy', mass=20, velocity=10)

# Potential energy
solver.solve_physics('potential_energy', mass=5, height=10)

# Power
solver.solve_physics('power', work=1000, time=5)
solver.solve_physics('power', force=50, velocity=20)
```

#### Electricity
```python
# Ohm's Law
solver.solve_physics('ohms_law', voltage=12, resistance=4)

# Electric power
solver.solve_physics('electric_power', voltage=120, current=5)

# Coulomb's Law
solver.solve_physics('coulombs_law', q1=1e-6, q2=2e-6, distance=0.1)

# Capacitance
solver.solve_physics('capacitance', charge=1e-6, voltage=10)
```

#### Waves
```python
# Wave speed
solver.solve_physics('wave_speed', frequency=440, wavelength=0.78)

# Wave frequency
solver.solve_physics('wave_frequency', speed=343, wavelength=0.78)
```

#### Thermodynamics
```python
# Ideal Gas Law
solver.solve_physics('ideal_gas_law', pressure=1, volume=22.4,
                     moles=1, temperature=273)

# Heat transfer
solver.solve_physics('heat_transfer', mass=100, specific_heat=4.18,
                     temperature_change=50)
```

### Chemistry Problems

The chemistry solver supports:

#### Moles and Mass
```python
# Moles from mass
solver.solve_chemistry('moles_from_mass', mass=18, molar_mass=18)

# Mass from moles
solver.solve_chemistry('mass_from_moles', moles=2.5, molar_mass=40)

# Molar mass calculation
solver.solve_chemistry('molar_mass', compound={'H': 2, 'O': 1})

# Molecules from moles
solver.solve_chemistry('molecules_from_moles', moles=2)

# Moles from molecules
solver.solve_chemistry('moles_from_molecules', molecules=1.2e24)
```

#### Solutions
```python
# Molarity
solver.solve_chemistry('molarity', moles=0.5, volume_L=2)

# Dilution
solver.solve_chemistry('dilution', M1=6, V1=0.1, M2=2)

# Percent composition
solver.solve_chemistry('percent_composition', element_mass=12,
                       total_mass=44)
```

#### Stoichiometry
```python
# Stoichiometry calculation
solver.solve_chemistry('stoichiometry', given_moles=3,
                       given_coefficient=2, desired_coefficient=2)

# Limiting reagent
solver.solve_chemistry('limiting_reagent',
                       reactant_moles={'H2': 3, 'O2': 1},
                       coefficients={'H2': 2, 'O2': 1})

# Percent yield
solver.solve_chemistry('percent_yield', actual_yield=18,
                       theoretical_yield=20)
```

#### Gas Laws
```python
# Ideal Gas Law
solver.solve_chemistry('ideal_gas_law', pressure=1, volume=22.4,
                       moles=1, temperature=273)

# Boyle's Law
solver.solve_chemistry('boyles_law', P1=2, V1=3, V2=6)

# Charles's Law
solver.solve_chemistry('charles_law', V1=2, T1=300, T2=450)

# Combined Gas Law
solver.solve_chemistry('combined_gas_law', P1=1, V1=2, T1=300,
                       P2=2, V2=1)
```

#### Equilibrium and pH
```python
# pH calculation
solver.solve_chemistry('ph_calculation', H_concentration=1e-7)

# pOH calculation
solver.solve_chemistry('poh_calculation', OH_concentration=1e-5)
```

#### Thermochemistry
```python
# Enthalpy change
solver.solve_chemistry('enthalpy_change', mass=100, specific_heat=4.18,
                       temperature_change=50)

# Heat capacity
solver.solve_chemistry('heat_capacity', heat=1000, temperature_change=25)
```

## API Reference

### Main Solver Interface

```python
solver = STEMSolver()

# Solve a problem
result = solver.solve(domain, problem_type, **kwargs)
# domain: 'math', 'physics', or 'chemistry'
# problem_type: specific problem type (see lists below)
# kwargs: problem-specific parameters

# Convenience methods
solver.solve_math(problem_type, **kwargs)
solver.solve_physics(problem_type, **kwargs)
solver.solve_chemistry(problem_type, **kwargs)

# Get available problems
available = solver.get_available_problems()
available_math = solver.get_available_problems('math')

# Format solution for display
formatted = solver.format_solution(result, verbose=True)
```

### Result Structure

All solver methods return a dictionary with the following structure:

```python
{
    'problem_type': str,        # Type of problem solved
    'solution': Any,            # The solution (number, list, dict, etc.)
    'steps': List[str],         # Step-by-step solution process
    'explanation': str,         # Educational explanation
    'units': str               # Units of the result (if applicable)
}
```

Error responses include:
```python
{
    'error': str,              # Error message
    'problem_type': str        # Original problem type attempted
}
```

## Examples

Run the example scripts to see the solver in action:

```bash
# Math examples
python examples/math_examples.py

# Physics examples
python examples/physics_examples.py

# Chemistry examples
python examples/chemistry_examples.py
```

## Testing

Run the test suite to verify functionality:

```bash
python tests/test_solver.py
```

## Architecture

The solver is built with a modular architecture:

```
src/
├── __init__.py              # Package initialization
├── solver.py                # Main STEMSolver interface
├── symbolic_engine.py       # Core symbolic computation engine
├── math_solver.py          # Mathematics problem solver
├── physics_solver.py       # Physics problem solver
└── chemistry_solver.py     # Chemistry problem solver
```

Each domain solver uses a rule-based approach where:
1. Problem types are mapped to specific solving functions
2. Each function implements the mathematical/scientific rules
3. Solutions include step-by-step explanations for education
4. The symbolic engine handles mathematical expressions

## Dependencies

- **SymPy** (≥1.12): Symbolic mathematics
- **NumPy** (≥1.24.0): Numerical computations
- **SciPy** (≥1.11.0): Scientific computing

## Contributing

Contributions are welcome! To add new problem types:

1. Add the solving function to the appropriate solver class
2. Register it in the `_initialize_rules()` method
3. Add examples and tests
4. Update documentation

## Educational Use

This solver is designed for educational purposes to:
- Help students check their work
- Provide step-by-step solutions
- Explain the reasoning behind solutions
- Support learning across STEM subjects

## License

[Add your license here]

## Future Enhancements

Potential additions:
- More advanced calculus (multivariable, differential equations)
- Advanced physics (relativity, quantum mechanics basics)
- Organic chemistry problems
- Interactive web interface
- Problem generation capabilities
- Visual representations of solutions
- Support for more units and conversions

## Contact

[Add contact information]

---

**Built with SymPy and Python for STEM Education**
