"""
Chemistry Problem Examples
Demonstrates various chemistry problem types that can be solved
"""

import sys
sys.path.insert(0, '/home/user/stem-problem-solver')

from src.solver import STEMSolver


def run_examples():
    solver = STEMSolver()

    print("=" * 70)
    print("CHEMISTRY EXAMPLES")
    print("=" * 70)

    # Example 1: Moles from Mass
    print("\n1. Moles from Mass: mass=18g, molar_mass=18 g/mol (H₂O)")
    print("-" * 70)
    result = solver.solve_chemistry('moles_from_mass', mass=18, molar_mass=18)
    print(solver.format_solution(result))

    # Example 2: Mass from Moles
    print("\n\n2. Mass from Moles: moles=2.5, molar_mass=40 g/mol (NaOH)")
    print("-" * 70)
    result = solver.solve_chemistry('mass_from_moles', moles=2.5, molar_mass=40)
    print(solver.format_solution(result))

    # Example 3: Molar Mass Calculation
    print("\n\n3. Molar Mass of H₂O")
    print("-" * 70)
    result = solver.solve_chemistry('molar_mass', compound={'H': 2, 'O': 1})
    print(solver.format_solution(result))

    # Example 4: Molecules from Moles
    print("\n\n4. Molecules from Moles: moles=2")
    print("-" * 70)
    result = solver.solve_chemistry('molecules_from_moles', moles=2)
    print(solver.format_solution(result))

    # Example 5: Molarity
    print("\n\n5. Molarity: moles=0.5, volume=2L")
    print("-" * 70)
    result = solver.solve_chemistry('molarity', moles=0.5, volume_L=2)
    print(solver.format_solution(result))

    # Example 6: Dilution
    print("\n\n6. Dilution: M₁=6M, V₁=100mL, find V₂ for M₂=2M")
    print("-" * 70)
    result = solver.solve_chemistry('dilution', M1=6, V1=0.1, M2=2)
    print(solver.format_solution(result))

    # Example 7: Percent Composition
    print("\n\n7. Percent Composition: element_mass=12g, total_mass=44g")
    print("-" * 70)
    result = solver.solve_chemistry('percent_composition',
                                   element_mass=12,
                                   total_mass=44)
    print(solver.format_solution(result))

    # Example 8: Stoichiometry
    print("\n\n8. Stoichiometry: 2H₂ + O₂ → 2H₂O")
    print("   Given 3 moles H₂, find moles H₂O")
    print("-" * 70)
    result = solver.solve_chemistry('stoichiometry',
                                   given_moles=3,
                                   given_coefficient=2,
                                   desired_coefficient=2)
    print(solver.format_solution(result))

    # Example 9: Limiting Reagent
    print("\n\n9. Limiting Reagent: 2H₂ + O₂ → 2H₂O")
    print("   H₂: 3 mol, O₂: 1 mol")
    print("-" * 70)
    result = solver.solve_chemistry('limiting_reagent',
                                   reactant_moles={'H2': 3, 'O2': 1},
                                   coefficients={'H2': 2, 'O2': 1})
    print(solver.format_solution(result))

    # Example 10: Percent Yield
    print("\n\n10. Percent Yield: actual=18g, theoretical=20g")
    print("-" * 70)
    result = solver.solve_chemistry('percent_yield',
                                   actual_yield=18,
                                   theoretical_yield=20)
    print(solver.format_solution(result))

    # Example 11: Ideal Gas Law
    print("\n\n11. Ideal Gas Law: P=?, V=2L, n=0.5mol, T=300K")
    print("-" * 70)
    result = solver.solve_chemistry('ideal_gas_law',
                                   volume=2,
                                   moles=0.5,
                                   temperature=300)
    print(solver.format_solution(result))

    # Example 12: Boyle's Law
    print("\n\n12. Boyle's Law: P₁=2atm, V₁=3L, V₂=6L, find P₂")
    print("-" * 70)
    result = solver.solve_chemistry('boyles_law', P1=2, V1=3, V2=6)
    print(solver.format_solution(result))

    # Example 13: Charles's Law
    print("\n\n13. Charles's Law: V₁=2L, T₁=300K, T₂=450K, find V₂")
    print("-" * 70)
    result = solver.solve_chemistry('charles_law', V1=2, T1=300, T2=450)
    print(solver.format_solution(result))

    # Example 14: pH Calculation
    print("\n\n14. pH from [H⁺]: [H⁺]=1e-7 M")
    print("-" * 70)
    result = solver.solve_chemistry('ph_calculation', H_concentration=1e-7)
    print(solver.format_solution(result))

    # Example 15: pOH Calculation
    print("\n\n15. pOH from [OH⁻]: [OH⁻]=1e-5 M")
    print("-" * 70)
    result = solver.solve_chemistry('poh_calculation', OH_concentration=1e-5)
    print(solver.format_solution(result))

    # Example 16: Heat Transfer
    print("\n\n16. Enthalpy Change: m=100g, c=4.18 J/(g·K), ΔT=50K")
    print("-" * 70)
    result = solver.solve_chemistry('enthalpy_change',
                                   mass=100,
                                   specific_heat=4.18,
                                   temperature_change=50)
    print(solver.format_solution(result))


if __name__ == '__main__':
    run_examples()
