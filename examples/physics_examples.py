"""
Physics Problem Examples
Demonstrates various physics problem types that can be solved
"""

import sys
sys.path.insert(0, '/home/user/stem-problem-solver')

from src.solver import STEMSolver


def run_examples():
    solver = STEMSolver()

    print("=" * 70)
    print("PHYSICS EXAMPLES")
    print("=" * 70)

    # Example 1: Velocity Calculation
    print("\n1. Average Velocity: displacement=100m, time=10s")
    print("-" * 70)
    result = solver.solve_physics('velocity', displacement=100, time=10)
    print(solver.format_solution(result))

    # Example 2: Acceleration
    print("\n\n2. Acceleration: v₀=5 m/s, v=15 m/s, t=2s")
    print("-" * 70)
    result = solver.solve_physics('acceleration',
                                 initial_velocity=5,
                                 final_velocity=15,
                                 time=2)
    print(solver.format_solution(result))

    # Example 3: Projectile Motion
    print("\n\n3. Projectile Motion: v₀=25 m/s, angle=30°")
    print("-" * 70)
    result = solver.solve_physics('projectile_motion',
                                 initial_velocity=25,
                                 angle_degrees=30)
    print(solver.format_solution(result))

    # Example 4: Force (Newton's Second Law)
    print("\n\n4. Force: mass=50kg, acceleration=3 m/s²")
    print("-" * 70)
    result = solver.solve_physics('force', mass=50, acceleration=3)
    print(solver.format_solution(result))

    # Example 5: Momentum
    print("\n\n5. Momentum: mass=10kg, velocity=15 m/s")
    print("-" * 70)
    result = solver.solve_physics('momentum', mass=10, velocity=15)
    print(solver.format_solution(result))

    # Example 6: Work
    print("\n\n6. Work: force=100N, displacement=5m, angle=0°")
    print("-" * 70)
    result = solver.solve_physics('work', force=100, displacement=5, angle_degrees=0)
    print(solver.format_solution(result))

    # Example 7: Kinetic Energy
    print("\n\n7. Kinetic Energy: mass=20kg, velocity=10 m/s")
    print("-" * 70)
    result = solver.solve_physics('kinetic_energy', mass=20, velocity=10)
    print(solver.format_solution(result))

    # Example 8: Potential Energy
    print("\n\n8. Gravitational Potential Energy: mass=5kg, height=10m")
    print("-" * 70)
    result = solver.solve_physics('potential_energy', mass=5, height=10)
    print(solver.format_solution(result))

    # Example 9: Power
    print("\n\n9. Power: work=1000J, time=5s")
    print("-" * 70)
    result = solver.solve_physics('power', work=1000, time=5)
    print(solver.format_solution(result))

    # Example 10: Ohm's Law
    print("\n\n10. Ohm's Law: voltage=12V, resistance=4Ω")
    print("-" * 70)
    result = solver.solve_physics('ohms_law', voltage=12, resistance=4)
    print(solver.format_solution(result))

    # Example 11: Electric Power
    print("\n\n11. Electric Power: voltage=120V, current=5A")
    print("-" * 70)
    result = solver.solve_physics('electric_power', voltage=120, current=5)
    print(solver.format_solution(result))

    # Example 12: Coulomb's Law
    print("\n\n12. Coulomb's Law: q₁=1e-6 C, q₂=2e-6 C, distance=0.1m")
    print("-" * 70)
    result = solver.solve_physics('coulombs_law', q1=1e-6, q2=2e-6, distance=0.1)
    print(solver.format_solution(result))

    # Example 13: Wave Speed
    print("\n\n13. Wave Speed: frequency=440 Hz, wavelength=0.78m")
    print("-" * 70)
    result = solver.solve_physics('wave_speed', frequency=440, wavelength=0.78)
    print(solver.format_solution(result))

    # Example 14: Ideal Gas Law
    print("\n\n14. Ideal Gas Law: P=1atm, V=?, n=1mol, T=273K")
    print("-" * 70)
    result = solver.solve_physics('ideal_gas_law',
                                 pressure=1,
                                 moles=1,
                                 temperature=273)
    print(solver.format_solution(result))


if __name__ == '__main__':
    run_examples()
