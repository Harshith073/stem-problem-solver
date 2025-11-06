"""
Chemistry Problem Solver
Handles stoichiometry, chemical equations, molarity, and other chemistry problems
"""

import sympy as sp
from sympy import symbols
from typing import Dict, List, Any, Tuple
from .symbolic_engine import SymbolicEngine
import re


class ChemistrySolver:
    """Rule-based solver for chemistry problems"""

    def __init__(self):
        self.engine = SymbolicEngine()
        self.rules = self._initialize_rules()
        self.constants = self._initialize_constants()

    def _initialize_constants(self) -> Dict:
        """Chemical constants"""
        return {
            'N_A': 6.022e23,  # Avogadro's number (1/mol)
            'R': 8.314,  # ideal gas constant (J/(mol⋅K))
            'R_L_atm': 0.0821,  # ideal gas constant (L⋅atm/(mol⋅K))
            'c': 2.998e8,  # speed of light (m/s)
            'h': 6.626e-34,  # Planck's constant (J⋅s)
            'F': 96485,  # Faraday constant (C/mol)
        }

    def _initialize_rules(self) -> Dict:
        """Initialize problem-solving rules for different chemistry topics"""
        return {
            # Moles and mass
            'moles_from_mass': self._moles_from_mass,
            'mass_from_moles': self._mass_from_moles,
            'molar_mass': self._calculate_molar_mass,
            'molecules_from_moles': self._molecules_from_moles,
            'moles_from_molecules': self._moles_from_molecules,

            # Solutions
            'molarity': self._calculate_molarity,
            'dilution': self._dilution_problem,
            'percent_composition': self._percent_composition,

            # Stoichiometry
            'stoichiometry': self._stoichiometry_calculation,
            'limiting_reagent': self._limiting_reagent,
            'percent_yield': self._percent_yield,

            # Gas laws
            'ideal_gas_law': self._ideal_gas_law,
            'combined_gas_law': self._combined_gas_law,
            'boyles_law': self._boyles_law,
            'charles_law': self._charles_law,

            # Thermochemistry
            'enthalpy_change': self._enthalpy_change,
            'heat_capacity': self._heat_capacity,

            # Equilibrium
            'equilibrium_constant': self._equilibrium_constant,
            'ph_calculation': self._ph_calculation,
            'poh_calculation': self._poh_calculation,
        }

    def solve(self, problem_type: str, **kwargs) -> Dict[str, Any]:
        """
        Solve a chemistry problem based on type and parameters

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
                'explanation': result.get('explanation', ''),
                'units': result.get('units', '')
            }
        except Exception as e:
            return {
                'error': f"Error solving problem: {str(e)}",
                'problem_type': problem_type
            }

    # Moles and Mass
    def _moles_from_mass(self, mass: float, molar_mass: float) -> Dict:
        """Calculate moles from mass: n = m/M"""
        moles = mass / molar_mass
        return {
            'solution': moles,
            'units': 'mol',
            'steps': [
                f"Formula: n = m/M",
                f"Given: m = {mass} g, M = {molar_mass} g/mol",
                f"Moles: n = {mass}/{molar_mass} = {moles:.4f} mol"
            ],
            'explanation': 'Moles calculated by dividing mass by molar mass'
        }

    def _mass_from_moles(self, moles: float, molar_mass: float) -> Dict:
        """Calculate mass from moles: m = n × M"""
        mass = moles * molar_mass
        return {
            'solution': mass,
            'units': 'g',
            'steps': [
                f"Formula: m = n × M",
                f"Given: n = {moles} mol, M = {molar_mass} g/mol",
                f"Mass: m = {moles} × {molar_mass} = {mass:.4f} g"
            ],
            'explanation': 'Mass calculated by multiplying moles by molar mass'
        }

    def _calculate_molar_mass(self, compound: Dict[str, int]) -> Dict:
        """
        Calculate molar mass from atomic composition
        Example: {'H': 2, 'O': 1} for H2O
        """
        # Common atomic masses
        atomic_masses = {
            'H': 1.008, 'C': 12.011, 'N': 14.007, 'O': 15.999,
            'Na': 22.990, 'Mg': 24.305, 'Al': 26.982, 'Si': 28.085,
            'P': 30.974, 'S': 32.065, 'Cl': 35.453, 'K': 39.098,
            'Ca': 40.078, 'Fe': 55.845, 'Cu': 63.546, 'Zn': 65.38,
            'Br': 79.904, 'Ag': 107.868, 'I': 126.904
        }

        molar_mass = 0
        steps = ["Molar mass calculation:"]

        for element, count in compound.items():
            if element not in atomic_masses:
                raise ValueError(f"Unknown element: {element}")
            contribution = atomic_masses[element] * count
            molar_mass += contribution
            steps.append(f"  {element}: {atomic_masses[element]} × {count} = {contribution:.3f} g/mol")

        steps.append(f"Total molar mass: {molar_mass:.3f} g/mol")

        return {
            'solution': molar_mass,
            'units': 'g/mol',
            'steps': steps,
            'explanation': 'Molar mass is the sum of atomic masses × atom counts'
        }

    def _molecules_from_moles(self, moles: float) -> Dict:
        """Convert moles to molecules using Avogadro's number"""
        N_A = self.constants['N_A']
        molecules = moles * N_A
        return {
            'solution': molecules,
            'units': 'molecules',
            'steps': [
                f"Formula: N = n × Nₐ",
                f"Given: n = {moles} mol",
                f"Avogadro's number: Nₐ = {N_A:.3e}",
                f"Molecules: N = {moles} × {N_A:.3e} = {molecules:.3e} molecules"
            ],
            'explanation': 'Number of molecules calculated using Avogadro\'s number'
        }

    def _moles_from_molecules(self, molecules: float) -> Dict:
        """Convert molecules to moles using Avogadro's number"""
        N_A = self.constants['N_A']
        moles = molecules / N_A
        return {
            'solution': moles,
            'units': 'mol',
            'steps': [
                f"Formula: n = N/Nₐ",
                f"Given: N = {molecules:.3e} molecules",
                f"Avogadro's number: Nₐ = {N_A:.3e}",
                f"Moles: n = {molecules:.3e}/{N_A:.3e} = {moles:.4f} mol"
            ],
            'explanation': 'Moles calculated by dividing molecules by Avogadro\'s number'
        }

    # Solutions
    def _calculate_molarity(self, moles: float = None, volume_L: float = None,
                           mass: float = None, molar_mass: float = None,
                           molarity: float = None) -> Dict:
        """
        Calculate molarity: M = n/V
        Can solve for molarity, moles, or volume
        """
        # If mass is given, convert to moles
        if mass is not None and molar_mass is not None and moles is None:
            moles = mass / molar_mass

        # Solve for missing variable
        if molarity is None and moles is not None and volume_L is not None:
            molarity = moles / volume_L
            variable = 'molarity'
            value = molarity
            units = 'M'
        elif moles is None and molarity is not None and volume_L is not None:
            moles = molarity * volume_L
            variable = 'moles'
            value = moles
            units = 'mol'
        elif volume_L is None and molarity is not None and moles is not None:
            volume_L = moles / molarity
            variable = 'volume'
            value = volume_L
            units = 'L'
        else:
            raise ValueError("Provide appropriate parameters to solve for one variable")

        return {
            'solution': value,
            'units': units,
            'steps': [
                f"Formula: M = n/V",
                f"Solving for {variable}",
                f"Result: {value:.4f} {units}"
            ],
            'explanation': 'Molarity is moles of solute per liter of solution'
        }

    def _dilution_problem(self, M1: float = None, V1: float = None,
                         M2: float = None, V2: float = None) -> Dict:
        """
        Dilution equation: M₁V₁ = M₂V₂
        Provide 3 of 4 parameters
        """
        if sum(x is None for x in [M1, V1, M2, V2]) != 1:
            raise ValueError("Provide exactly 3 of 4 parameters")

        if M1 is None:
            M1 = (M2 * V2) / V1
            variable = 'initial molarity (M₁)'
            value = M1
            units = 'M'
        elif V1 is None:
            V1 = (M2 * V2) / M1
            variable = 'initial volume (V₁)'
            value = V1
            units = 'L'
        elif M2 is None:
            M2 = (M1 * V1) / V2
            variable = 'final molarity (M₂)'
            value = M2
            units = 'M'
        else:
            V2 = (M1 * V1) / M2
            variable = 'final volume (V₂)'
            value = V2
            units = 'L'

        return {
            'solution': value,
            'units': units,
            'steps': [
                f"Dilution equation: M₁V₁ = M₂V₂",
                f"Solving for {variable}",
                f"Result: {value:.4f} {units}"
            ],
            'explanation': 'Dilution maintains constant moles of solute'
        }

    def _percent_composition(self, element_mass: float, total_mass: float) -> Dict:
        """Calculate percent composition"""
        percent = (element_mass / total_mass) * 100
        return {
            'solution': percent,
            'units': '%',
            'steps': [
                f"Formula: % = (element mass / total mass) × 100%",
                f"Given: element mass = {element_mass} g, total mass = {total_mass} g",
                f"Percent composition: ({element_mass}/{total_mass}) × 100% = {percent:.2f}%"
            ],
            'explanation': 'Percent composition is the mass percentage of an element in a compound'
        }

    # Stoichiometry
    def _stoichiometry_calculation(self, given_moles: float, given_coefficient: int,
                                   desired_coefficient: int) -> Dict:
        """
        Stoichiometry calculation using mole ratios
        Example: 2H₂ + O₂ → 2H₂O
        If given 3 moles of H₂ (coefficient 2), find moles of H₂O (coefficient 2)
        """
        desired_moles = given_moles * (desired_coefficient / given_coefficient)
        return {
            'solution': desired_moles,
            'units': 'mol',
            'steps': [
                f"Given: {given_moles} mol with coefficient {given_coefficient}",
                f"Mole ratio: {given_coefficient}:{desired_coefficient}",
                f"Desired moles: {given_moles} × ({desired_coefficient}/{given_coefficient}) = {desired_moles:.4f} mol"
            ],
            'explanation': 'Stoichiometry uses mole ratios from balanced equations'
        }

    def _limiting_reagent(self, reactant_moles: Dict[str, float],
                         coefficients: Dict[str, int]) -> Dict:
        """
        Determine limiting reagent
        reactant_moles: {'A': 2.0, 'B': 3.0}
        coefficients: {'A': 2, 'B': 1} for equation 2A + B → products
        """
        ratios = {}
        for reactant, moles in reactant_moles.items():
            if reactant not in coefficients:
                raise ValueError(f"Coefficient not provided for {reactant}")
            ratios[reactant] = moles / coefficients[reactant]

        limiting = min(ratios, key=ratios.get)
        limiting_ratio = ratios[limiting]

        steps = [
            "Calculating mole-to-coefficient ratios:",
            *[f"  {r}: {reactant_moles[r]}/{coefficients[r]} = {ratios[r]:.4f}" for r in ratios],
            f"Limiting reagent: {limiting} (smallest ratio)"
        ]

        return {
            'solution': limiting,
            'limiting_ratio': limiting_ratio,
            'all_ratios': ratios,
            'steps': steps,
            'explanation': 'Limiting reagent has the smallest mole-to-coefficient ratio'
        }

    def _percent_yield(self, actual_yield: float, theoretical_yield: float) -> Dict:
        """Calculate percent yield"""
        percent = (actual_yield / theoretical_yield) * 100
        return {
            'solution': percent,
            'units': '%',
            'steps': [
                f"Formula: % yield = (actual/theoretical) × 100%",
                f"Given: actual = {actual_yield}, theoretical = {theoretical_yield}",
                f"Percent yield: ({actual_yield}/{theoretical_yield}) × 100% = {percent:.2f}%"
            ],
            'explanation': 'Percent yield compares actual to theoretical product yield'
        }

    # Gas Laws
    def _ideal_gas_law(self, pressure: float = None, volume: float = None,
                      moles: float = None, temperature: float = None) -> Dict:
        """Ideal Gas Law: PV = nRT"""
        R = self.constants['R_L_atm']  # Using L⋅atm/(mol⋅K)

        if sum(x is None for x in [pressure, volume, moles, temperature]) != 1:
            raise ValueError("Provide exactly 3 of 4 parameters")

        if pressure is None:
            pressure = (moles * R * temperature) / volume
            variable = 'pressure'
            value = pressure
            units = 'atm'
        elif volume is None:
            volume = (moles * R * temperature) / pressure
            variable = 'volume'
            value = volume
            units = 'L'
        elif moles is None:
            moles = (pressure * volume) / (R * temperature)
            variable = 'moles'
            value = moles
            units = 'mol'
        else:
            temperature = (pressure * volume) / (moles * R)
            variable = 'temperature'
            value = temperature
            units = 'K'

        return {
            'solution': value,
            'units': units,
            'steps': [
                f"Ideal Gas Law: PV = nRT",
                f"R = {R} L⋅atm/(mol⋅K)",
                f"Solving for {variable}",
                f"Result: {value:.4f} {units}"
            ],
            'explanation': 'Ideal Gas Law relates pressure, volume, moles, and temperature'
        }

    def _combined_gas_law(self, P1: float = None, V1: float = None, T1: float = None,
                         P2: float = None, V2: float = None, T2: float = None) -> Dict:
        """
        Combined Gas Law: P₁V₁/T₁ = P₂V₂/T₂
        Provide 5 of 6 parameters
        """
        if sum(x is None for x in [P1, V1, T1, P2, V2, T2]) != 1:
            raise ValueError("Provide exactly 5 of 6 parameters")

        if P1 is None:
            P1 = (P2 * V2 * T1) / (V1 * T2)
            variable = 'P₁'
            value = P1
            units = 'atm'
        elif V1 is None:
            V1 = (P2 * V2 * T1) / (P1 * T2)
            variable = 'V₁'
            value = V1
            units = 'L'
        elif T1 is None:
            T1 = (P1 * V1 * T2) / (P2 * V2)
            variable = 'T₁'
            value = T1
            units = 'K'
        elif P2 is None:
            P2 = (P1 * V1 * T2) / (V2 * T1)
            variable = 'P₂'
            value = P2
            units = 'atm'
        elif V2 is None:
            V2 = (P1 * V1 * T2) / (P2 * T1)
            variable = 'V₂'
            value = V2
            units = 'L'
        else:
            T2 = (P2 * V2 * T1) / (P1 * V1)
            variable = 'T₂'
            value = T2
            units = 'K'

        return {
            'solution': value,
            'units': units,
            'steps': [
                f"Combined Gas Law: P₁V₁/T₁ = P₂V₂/T₂",
                f"Solving for {variable}",
                f"Result: {value:.4f} {units}"
            ],
            'explanation': 'Combined Gas Law for changing conditions'
        }

    def _boyles_law(self, P1: float = None, V1: float = None,
                   P2: float = None, V2: float = None) -> Dict:
        """Boyle's Law: P₁V₁ = P₂V₂ (constant T)"""
        if sum(x is None for x in [P1, V1, P2, V2]) != 1:
            raise ValueError("Provide exactly 3 of 4 parameters")

        if P1 is None:
            P1 = (P2 * V2) / V1
            variable = 'P₁'
            value = P1
            units = 'atm'
        elif V1 is None:
            V1 = (P2 * V2) / P1
            variable = 'V₁'
            value = V1
            units = 'L'
        elif P2 is None:
            P2 = (P1 * V1) / V2
            variable = 'P₂'
            value = P2
            units = 'atm'
        else:
            V2 = (P1 * V1) / P2
            variable = 'V₂'
            value = V2
            units = 'L'

        return {
            'solution': value,
            'units': units,
            'steps': [
                f"Boyle's Law: P₁V₁ = P₂V₂",
                f"Solving for {variable}",
                f"Result: {value:.4f} {units}"
            ],
            'explanation': 'Boyle\'s Law: pressure and volume are inversely proportional at constant temperature'
        }

    def _charles_law(self, V1: float = None, T1: float = None,
                    V2: float = None, T2: float = None) -> Dict:
        """Charles's Law: V₁/T₁ = V₂/T₂ (constant P)"""
        if sum(x is None for x in [V1, T1, V2, T2]) != 1:
            raise ValueError("Provide exactly 3 of 4 parameters")

        if V1 is None:
            V1 = (V2 * T1) / T2
            variable = 'V₁'
            value = V1
            units = 'L'
        elif T1 is None:
            T1 = (V1 * T2) / V2
            variable = 'T₁'
            value = T1
            units = 'K'
        elif V2 is None:
            V2 = (V1 * T2) / T1
            variable = 'V₂'
            value = V2
            units = 'L'
        else:
            T2 = (V2 * T1) / V1
            variable = 'T₂'
            value = T2
            units = 'K'

        return {
            'solution': value,
            'units': units,
            'steps': [
                f"Charles's Law: V₁/T₁ = V₂/T₂",
                f"Solving for {variable}",
                f"Result: {value:.4f} {units}"
            ],
            'explanation': 'Charles\'s Law: volume and temperature are directly proportional at constant pressure'
        }

    # Thermochemistry
    def _enthalpy_change(self, mass: float, specific_heat: float, temperature_change: float) -> Dict:
        """Calculate enthalpy change: ΔH = mcΔT"""
        delta_h = mass * specific_heat * temperature_change
        return {
            'solution': delta_h,
            'units': 'J',
            'steps': [
                f"Formula: ΔH = mcΔT",
                f"Given: m = {mass} g, c = {specific_heat} J/(g⋅K), ΔT = {temperature_change} K",
                f"Enthalpy change: ΔH = {mass} × {specific_heat} × {temperature_change} = {delta_h} J"
            ],
            'explanation': 'Enthalpy change is heat absorbed or released'
        }

    def _heat_capacity(self, heat: float, temperature_change: float) -> Dict:
        """Calculate heat capacity: C = Q/ΔT"""
        if temperature_change == 0:
            raise ValueError("Temperature change cannot be zero")

        heat_capacity = heat / temperature_change
        return {
            'solution': heat_capacity,
            'units': 'J/K',
            'steps': [
                f"Formula: C = Q/ΔT",
                f"Given: Q = {heat} J, ΔT = {temperature_change} K",
                f"Heat capacity: C = {heat}/{temperature_change} = {heat_capacity:.4f} J/K"
            ],
            'explanation': 'Heat capacity is heat required per degree temperature change'
        }

    # Equilibrium and pH
    def _equilibrium_constant(self, products: List[float], reactants: List[float],
                             product_coeffs: List[int], reactant_coeffs: List[int]) -> Dict:
        """
        Calculate equilibrium constant: K = [products]^coeffs / [reactants]^coeffs
        """
        K_numerator = 1
        K_denominator = 1

        for conc, coeff in zip(products, product_coeffs):
            K_numerator *= conc ** coeff

        for conc, coeff in zip(reactants, reactant_coeffs):
            K_denominator *= conc ** coeff

        K = K_numerator / K_denominator

        return {
            'solution': K,
            'steps': [
                f"Equilibrium constant: K = [products]^n / [reactants]^m",
                f"K = {K:.4e}"
            ],
            'explanation': 'Equilibrium constant relates concentrations at equilibrium'
        }

    def _ph_calculation(self, H_concentration: float = None, pH: float = None) -> Dict:
        """Calculate pH from [H⁺] or vice versa: pH = -log[H⁺]"""
        import math

        if pH is None and H_concentration is not None:
            pH = -math.log10(H_concentration)
            return {
                'solution': pH,
                'steps': [
                    f"Formula: pH = -log[H⁺]",
                    f"Given: [H⁺] = {H_concentration} M",
                    f"pH = -log({H_concentration}) = {pH:.2f}"
                ],
                'explanation': 'pH is the negative logarithm of hydrogen ion concentration'
            }
        elif H_concentration is None and pH is not None:
            H_concentration = 10 ** (-pH)
            return {
                'solution': H_concentration,
                'units': 'M',
                'steps': [
                    f"Formula: [H⁺] = 10^(-pH)",
                    f"Given: pH = {pH}",
                    f"[H⁺] = 10^(-{pH}) = {H_concentration:.4e} M"
                ],
                'explanation': 'Hydrogen ion concentration calculated from pH'
            }
        else:
            raise ValueError("Provide either H_concentration or pH")

    def _poh_calculation(self, OH_concentration: float = None, pOH: float = None) -> Dict:
        """Calculate pOH from [OH⁻] or vice versa: pOH = -log[OH⁻]"""
        import math

        if pOH is None and OH_concentration is not None:
            pOH = -math.log10(OH_concentration)
            return {
                'solution': pOH,
                'steps': [
                    f"Formula: pOH = -log[OH⁻]",
                    f"Given: [OH⁻] = {OH_concentration} M",
                    f"pOH = -log({OH_concentration}) = {pOH:.2f}"
                ],
                'explanation': 'pOH is the negative logarithm of hydroxide ion concentration'
            }
        elif OH_concentration is None and pOH is not None:
            OH_concentration = 10 ** (-pOH)
            return {
                'solution': OH_concentration,
                'units': 'M',
                'steps': [
                    f"Formula: [OH⁻] = 10^(-pOH)",
                    f"Given: pOH = {pOH}",
                    f"[OH⁻] = 10^(-{pOH}) = {OH_concentration:.4e} M"
                ],
                'explanation': 'Hydroxide ion concentration calculated from pOH'
            }
        else:
            raise ValueError("Provide either OH_concentration or pOH")
