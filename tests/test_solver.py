"""
Unit Tests for STEM Problem Solver
Tests core functionality of math, physics, and chemistry solvers
"""

import sys
sys.path.insert(0, '/home/user/stem-problem-solver')

from src.solver import STEMSolver
import math


def test_math_solver():
    """Test mathematics solver functionality"""
    solver = STEMSolver()
    print("\n" + "=" * 70)
    print("TESTING MATH SOLVER")
    print("=" * 70)

    # Test 1: Quadratic Equation
    print("\nTest 1: Quadratic Equation x² - 5x + 6 = 0")
    result = solver.solve_math('quadratic_equation', a=1, b=-5, c=6)
    assert 'solution' in result
    assert 2 in result['solution'] and 3 in result['solution']
    print("✓ Passed: Solutions are [2, 3]")

    # Test 2: Circle Area
    print("\nTest 2: Circle Area (radius=5)")
    result = solver.solve_math('circle_area', radius=5)
    expected = math.pi * 25
    assert abs(result['solution'] - expected) < 0.01
    print(f"✓ Passed: Area is {result['solution']:.4f}")

    # Test 3: Pythagorean Theorem
    print("\nTest 3: Pythagorean Theorem (a=3, b=4)")
    result = solver.solve_math('pythagorean', a=3, b=4)
    assert abs(result['solution'] - 5) < 0.01
    print("✓ Passed: Hypotenuse is 5")

    # Test 4: Triangle Area
    print("\nTest 4: Triangle Area (base=10, height=6)")
    result = solver.solve_math('triangle_area', base=10, height=6)
    assert result['solution'] == 30
    print("✓ Passed: Area is 30")

    print("\n✓ All Math Tests Passed!")


def test_physics_solver():
    """Test physics solver functionality"""
    solver = STEMSolver()
    print("\n" + "=" * 70)
    print("TESTING PHYSICS SOLVER")
    print("=" * 70)

    # Test 1: Velocity
    print("\nTest 1: Velocity (displacement=100m, time=10s)")
    result = solver.solve_physics('velocity', displacement=100, time=10)
    assert result['solution'] == 10
    print("✓ Passed: Velocity is 10 m/s")

    # Test 2: Force
    print("\nTest 2: Force (mass=10kg, acceleration=5 m/s²)")
    result = solver.solve_physics('force', mass=10, acceleration=5)
    assert result['solution'] == 50
    print("✓ Passed: Force is 50 N")

    # Test 3: Kinetic Energy
    print("\nTest 3: Kinetic Energy (mass=2kg, velocity=10 m/s)")
    result = solver.solve_physics('kinetic_energy', mass=2, velocity=10)
    assert result['solution'] == 100
    print("✓ Passed: Kinetic Energy is 100 J")

    # Test 4: Ohm's Law
    print("\nTest 4: Ohm's Law (voltage=12V, resistance=4Ω)")
    result = solver.solve_physics('ohms_law', voltage=12, resistance=4)
    assert result['solution'] == 3
    print("✓ Passed: Current is 3 A")

    # Test 5: Power
    print("\nTest 5: Power (work=500J, time=10s)")
    result = solver.solve_physics('power', work=500, time=10)
    assert result['solution'] == 50
    print("✓ Passed: Power is 50 W")

    print("\n✓ All Physics Tests Passed!")


def test_chemistry_solver():
    """Test chemistry solver functionality"""
    solver = STEMSolver()
    print("\n" + "=" * 70)
    print("TESTING CHEMISTRY SOLVER")
    print("=" * 70)

    # Test 1: Moles from Mass
    print("\nTest 1: Moles from Mass (mass=18g, molar_mass=18 g/mol)")
    result = solver.solve_chemistry('moles_from_mass', mass=18, molar_mass=18)
    assert abs(result['solution'] - 1) < 0.01
    print("✓ Passed: Moles is 1 mol")

    # Test 2: Mass from Moles
    print("\nTest 2: Mass from Moles (moles=2, molar_mass=40 g/mol)")
    result = solver.solve_chemistry('mass_from_moles', moles=2, molar_mass=40)
    assert result['solution'] == 80
    print("✓ Passed: Mass is 80 g")

    # Test 3: Molarity
    print("\nTest 3: Molarity (moles=0.5, volume=2L)")
    result = solver.solve_chemistry('molarity', moles=0.5, volume_L=2)
    assert abs(result['solution'] - 0.25) < 0.01
    print("✓ Passed: Molarity is 0.25 M")

    # Test 4: Dilution
    print("\nTest 4: Dilution (M1=6M, V1=0.1L, M2=2M)")
    result = solver.solve_chemistry('dilution', M1=6, V1=0.1, M2=2)
    assert abs(result['solution'] - 0.3) < 0.01
    print("✓ Passed: Final volume is 0.3 L")

    # Test 5: Percent Yield
    print("\nTest 5: Percent Yield (actual=18, theoretical=20)")
    result = solver.solve_chemistry('percent_yield', actual_yield=18, theoretical_yield=20)
    assert result['solution'] == 90
    print("✓ Passed: Percent yield is 90%")

    # Test 6: Boyle's Law
    print("\nTest 6: Boyle's Law (P1=2atm, V1=3L, V2=6L)")
    result = solver.solve_chemistry('boyles_law', P1=2, V1=3, V2=6)
    assert abs(result['solution'] - 1) < 0.01
    print("✓ Passed: P2 is 1 atm")

    # Test 7: pH Calculation
    print("\nTest 7: pH from [H⁺]=1e-7 M")
    result = solver.solve_chemistry('ph_calculation', H_concentration=1e-7)
    assert abs(result['solution'] - 7) < 0.01
    print("✓ Passed: pH is 7 (neutral)")

    print("\n✓ All Chemistry Tests Passed!")


def test_solver_interface():
    """Test main solver interface"""
    solver = STEMSolver()
    print("\n" + "=" * 70)
    print("TESTING SOLVER INTERFACE")
    print("=" * 70)

    # Test 1: Get available problems
    print("\nTest 1: Get available problems")
    available = solver.get_available_problems()
    assert 'math' in available
    assert 'physics' in available
    assert 'chemistry' in available
    print("✓ Passed: All domains available")

    # Test 2: Solve using domain parameter
    print("\nTest 2: Solve using domain parameter")
    result = solver.solve('math', 'circle_area', radius=10)
    assert 'solution' in result
    print("✓ Passed: Domain-based solving works")

    # Test 3: Format solution
    print("\nTest 3: Format solution")
    result = solver.solve('physics', 'force', mass=5, acceleration=10)
    formatted = solver.format_solution(result)
    assert 'Solution:' in formatted
    assert '50' in formatted
    print("✓ Passed: Solution formatting works")

    # Test 4: Error handling
    print("\nTest 4: Error handling")
    result = solver.solve('invalid_domain', 'some_problem')
    assert 'error' in result
    print("✓ Passed: Invalid domain handled correctly")

    print("\n✓ All Interface Tests Passed!")


def run_all_tests():
    """Run all test suites"""
    print("\n" + "=" * 70)
    print("STEM PROBLEM SOLVER - TEST SUITE")
    print("=" * 70)

    try:
        test_math_solver()
        test_physics_solver()
        test_chemistry_solver()
        test_solver_interface()

        print("\n" + "=" * 70)
        print("✓✓✓ ALL TESTS PASSED ✓✓✓")
        print("=" * 70)
        return True

    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        return False
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)
