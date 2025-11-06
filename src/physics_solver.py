"""
Physics Problem Solver
Handles mechanics, electricity, thermodynamics, and other physics problems
"""

import sympy as sp
from sympy import symbols, sqrt, pi
from typing import Dict, List, Any
from .symbolic_engine import SymbolicEngine


class PhysicsSolver:
    """Rule-based solver for physics problems"""

    def __init__(self):
        self.engine = SymbolicEngine()
        self.rules = self._initialize_rules()
        self.constants = self._initialize_constants()

    def _initialize_constants(self) -> Dict:
        """Physical constants"""
        return {
            'g': 9.81,  # gravitational acceleration (m/s²)
            'G': 6.674e-11,  # gravitational constant (N⋅m²/kg²)
            'c': 2.998e8,  # speed of light (m/s)
            'k': 8.988e9,  # Coulomb's constant (N⋅m²/C²)
            'epsilon_0': 8.854e-12,  # permittivity of free space (F/m)
            'mu_0': 1.257e-6,  # permeability of free space (H/m)
            'h': 6.626e-34,  # Planck's constant (J⋅s)
            'R': 8.314,  # ideal gas constant (J/(mol⋅K))
            'N_A': 6.022e23,  # Avogadro's number (1/mol)
            'k_B': 1.381e-23,  # Boltzmann constant (J/K)
        }

    def _initialize_rules(self) -> Dict:
        """Initialize problem-solving rules for different physics topics"""
        return {
            # Kinematics
            'velocity': self._calculate_velocity,
            'acceleration': self._calculate_acceleration,
            'displacement': self._calculate_displacement,
            'kinematic_equation': self._solve_kinematic,
            'projectile_motion': self._projectile_motion,

            # Dynamics
            'force': self._calculate_force,
            'momentum': self._calculate_momentum,
            'impulse': self._calculate_impulse,
            'work': self._calculate_work,
            'kinetic_energy': self._calculate_kinetic_energy,
            'potential_energy': self._calculate_potential_energy,
            'power': self._calculate_power,

            # Electricity
            'ohms_law': self._ohms_law,
            'electric_power': self._electric_power,
            'coulombs_law': self._coulombs_law,
            'capacitance': self._capacitance,

            # Waves and Optics
            'wave_speed': self._wave_speed,
            'wave_frequency': self._wave_frequency,

            # Thermodynamics
            'ideal_gas_law': self._ideal_gas_law,
            'heat_transfer': self._heat_transfer,
        }

    def solve(self, problem_type: str, **kwargs) -> Dict[str, Any]:
        """
        Solve a physics problem based on type and parameters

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

    # Kinematics
    def _calculate_velocity(self, displacement: float = None, time: float = None,
                           initial_velocity: float = None, acceleration: float = None) -> Dict:
        """Calculate velocity using v = v₀ + at or v = d/t"""
        if displacement is not None and time is not None and time != 0:
            velocity = displacement / time
            return {
                'solution': velocity,
                'units': 'm/s',
                'steps': [
                    f"Formula: v = d/t",
                    f"Given: d = {displacement} m, t = {time} s",
                    f"Velocity: v = {displacement}/{time} = {velocity} m/s"
                ],
                'explanation': 'Average velocity calculated from displacement and time'
            }
        elif initial_velocity is not None and acceleration is not None and time is not None:
            velocity = initial_velocity + acceleration * time
            return {
                'solution': velocity,
                'units': 'm/s',
                'steps': [
                    f"Formula: v = v₀ + at",
                    f"Given: v₀ = {initial_velocity} m/s, a = {acceleration} m/s², t = {time} s",
                    f"Velocity: v = {initial_velocity} + {acceleration} × {time} = {velocity} m/s"
                ],
                'explanation': 'Final velocity calculated using kinematic equation'
            }
        else:
            raise ValueError("Provide either (displacement, time) or (initial_velocity, acceleration, time)")

    def _calculate_acceleration(self, initial_velocity: float, final_velocity: float, time: float) -> Dict:
        """Calculate acceleration: a = (v - v₀)/t"""
        if time == 0:
            raise ValueError("Time cannot be zero")

        acceleration = (final_velocity - initial_velocity) / time
        return {
            'solution': acceleration,
            'units': 'm/s²',
            'steps': [
                f"Formula: a = (v - v₀)/t",
                f"Given: v₀ = {initial_velocity} m/s, v = {final_velocity} m/s, t = {time} s",
                f"Acceleration: a = ({final_velocity} - {initial_velocity})/{time} = {acceleration} m/s²"
            ],
            'explanation': 'Acceleration calculated from velocity change over time'
        }

    def _calculate_displacement(self, initial_velocity: float, time: float, acceleration: float = 0) -> Dict:
        """Calculate displacement: d = v₀t + ½at²"""
        displacement = initial_velocity * time + 0.5 * acceleration * time**2
        return {
            'solution': displacement,
            'units': 'm',
            'steps': [
                f"Formula: d = v₀t + ½at²",
                f"Given: v₀ = {initial_velocity} m/s, t = {time} s, a = {acceleration} m/s²",
                f"Displacement: d = {initial_velocity}×{time} + ½×{acceleration}×{time}² = {displacement} m"
            ],
            'explanation': 'Displacement calculated using kinematic equation'
        }

    def _solve_kinematic(self, **kwargs) -> Dict:
        """
        Solve kinematic equations with given parameters
        Variables: v₀, v, a, t, d
        """
        v0 = kwargs.get('initial_velocity')
        v = kwargs.get('final_velocity')
        a = kwargs.get('acceleration')
        t = kwargs.get('time')
        d = kwargs.get('displacement')

        # v = v₀ + at
        if v is None and v0 is not None and a is not None and t is not None:
            v = v0 + a * t
            return self._format_kinematic_result('final_velocity', v, 'm/s', v0, v, a, t, d)

        # d = v₀t + ½at²
        if d is None and v0 is not None and t is not None and a is not None:
            d = v0 * t + 0.5 * a * t**2
            return self._format_kinematic_result('displacement', d, 'm', v0, v, a, t, d)

        # v² = v₀² + 2ad
        if v is None and v0 is not None and a is not None and d is not None:
            v_squared = v0**2 + 2 * a * d
            v = float(sqrt(abs(v_squared))) if v_squared >= 0 else None
            return self._format_kinematic_result('final_velocity', v, 'm/s', v0, v, a, t, d)

        raise ValueError("Insufficient parameters to solve kinematic equation")

    def _format_kinematic_result(self, variable: str, value: float, units: str,
                                 v0, v, a, t, d) -> Dict:
        """Format kinematic equation result"""
        return {
            'solution': value,
            'units': units,
            'steps': [
                f"Kinematic equation solved for {variable}",
                f"Result: {value} {units}"
            ],
            'explanation': f'Calculated {variable} using kinematic equations'
        }

    def _projectile_motion(self, initial_velocity: float, angle_degrees: float,
                          gravity: float = None) -> Dict:
        """Calculate projectile motion parameters"""
        if gravity is None:
            gravity = self.constants['g']

        angle_rad = angle_degrees * pi / 180
        v0_x = initial_velocity * sp.cos(angle_rad)
        v0_y = initial_velocity * sp.sin(angle_rad)

        # Time of flight
        time_of_flight = float(2 * v0_y / gravity)

        # Maximum height
        max_height = float(v0_y**2 / (2 * gravity))

        # Range
        range_horizontal = float(v0_x * time_of_flight)

        return {
            'solution': {
                'time_of_flight': time_of_flight,
                'max_height': max_height,
                'range': range_horizontal
            },
            'units': {'time': 's', 'height': 'm', 'range': 'm'},
            'steps': [
                f"Initial velocity: v₀ = {initial_velocity} m/s at {angle_degrees}°",
                f"Horizontal component: v₀ₓ = {float(v0_x):.2f} m/s",
                f"Vertical component: v₀ᵧ = {float(v0_y):.2f} m/s",
                f"Time of flight: t = 2v₀ᵧ/g = {time_of_flight:.2f} s",
                f"Maximum height: h = v₀ᵧ²/(2g) = {max_height:.2f} m",
                f"Range: R = v₀ₓ × t = {range_horizontal:.2f} m"
            ],
            'explanation': 'Projectile motion analyzed by decomposing into horizontal and vertical components'
        }

    # Dynamics
    def _calculate_force(self, mass: float, acceleration: float) -> Dict:
        """Newton's second law: F = ma"""
        force = mass * acceleration
        return {
            'solution': force,
            'units': 'N',
            'steps': [
                f"Formula: F = ma",
                f"Given: m = {mass} kg, a = {acceleration} m/s²",
                f"Force: F = {mass} × {acceleration} = {force} N"
            ],
            'explanation': "Newton's second law of motion"
        }

    def _calculate_momentum(self, mass: float, velocity: float) -> Dict:
        """Calculate momentum: p = mv"""
        momentum = mass * velocity
        return {
            'solution': momentum,
            'units': 'kg⋅m/s',
            'steps': [
                f"Formula: p = mv",
                f"Given: m = {mass} kg, v = {velocity} m/s",
                f"Momentum: p = {mass} × {velocity} = {momentum} kg⋅m/s"
            ],
            'explanation': 'Momentum is the product of mass and velocity'
        }

    def _calculate_impulse(self, force: float, time: float) -> Dict:
        """Calculate impulse: J = FΔt"""
        impulse = force * time
        return {
            'solution': impulse,
            'units': 'N⋅s',
            'steps': [
                f"Formula: J = FΔt",
                f"Given: F = {force} N, Δt = {time} s",
                f"Impulse: J = {force} × {time} = {impulse} N⋅s"
            ],
            'explanation': 'Impulse equals change in momentum'
        }

    def _calculate_work(self, force: float, displacement: float, angle_degrees: float = 0) -> Dict:
        """Calculate work: W = Fd cos(θ)"""
        angle_rad = angle_degrees * pi / 180
        work = float(force * displacement * sp.cos(angle_rad))
        return {
            'solution': work,
            'units': 'J',
            'steps': [
                f"Formula: W = Fd cos(θ)",
                f"Given: F = {force} N, d = {displacement} m, θ = {angle_degrees}°",
                f"Work: W = {force} × {displacement} × cos({angle_degrees}°) = {work:.2f} J"
            ],
            'explanation': 'Work is force times displacement in the direction of force'
        }

    def _calculate_kinetic_energy(self, mass: float, velocity: float) -> Dict:
        """Calculate kinetic energy: KE = ½mv²"""
        ke = 0.5 * mass * velocity**2
        return {
            'solution': ke,
            'units': 'J',
            'steps': [
                f"Formula: KE = ½mv²",
                f"Given: m = {mass} kg, v = {velocity} m/s",
                f"Kinetic Energy: KE = ½ × {mass} × {velocity}² = {ke} J"
            ],
            'explanation': 'Kinetic energy is the energy of motion'
        }

    def _calculate_potential_energy(self, mass: float, height: float, gravity: float = None) -> Dict:
        """Calculate gravitational potential energy: PE = mgh"""
        if gravity is None:
            gravity = self.constants['g']

        pe = mass * gravity * height
        return {
            'solution': pe,
            'units': 'J',
            'steps': [
                f"Formula: PE = mgh",
                f"Given: m = {mass} kg, g = {gravity} m/s², h = {height} m",
                f"Potential Energy: PE = {mass} × {gravity} × {height} = {pe} J"
            ],
            'explanation': 'Gravitational potential energy depends on height'
        }

    def _calculate_power(self, work: float = None, time: float = None,
                        force: float = None, velocity: float = None) -> Dict:
        """Calculate power: P = W/t or P = Fv"""
        if work is not None and time is not None and time != 0:
            power = work / time
            return {
                'solution': power,
                'units': 'W',
                'steps': [
                    f"Formula: P = W/t",
                    f"Given: W = {work} J, t = {time} s",
                    f"Power: P = {work}/{time} = {power} W"
                ],
                'explanation': 'Power is the rate of doing work'
            }
        elif force is not None and velocity is not None:
            power = force * velocity
            return {
                'solution': power,
                'units': 'W',
                'steps': [
                    f"Formula: P = Fv",
                    f"Given: F = {force} N, v = {velocity} m/s",
                    f"Power: P = {force} × {velocity} = {power} W"
                ],
                'explanation': 'Power is force times velocity'
            }
        else:
            raise ValueError("Provide either (work, time) or (force, velocity)")

    # Electricity
    def _ohms_law(self, voltage: float = None, current: float = None, resistance: float = None) -> Dict:
        """Ohm's Law: V = IR"""
        if sum(x is None for x in [voltage, current, resistance]) != 1:
            raise ValueError("Provide exactly 2 of 3 parameters")

        if voltage is None:
            voltage = current * resistance
            variable = 'voltage'
            value = voltage
            units = 'V'
        elif current is None:
            current = voltage / resistance
            variable = 'current'
            value = current
            units = 'A'
        else:
            resistance = voltage / current
            variable = 'resistance'
            value = resistance
            units = 'Ω'

        return {
            'solution': value,
            'units': units,
            'steps': [
                f"Ohm's Law: V = IR",
                f"Solving for {variable}",
                f"Result: {value:.4f} {units}"
            ],
            'explanation': "Ohm's Law relates voltage, current, and resistance"
        }

    def _electric_power(self, voltage: float = None, current: float = None, resistance: float = None) -> Dict:
        """Electric power: P = VI = I²R = V²/R"""
        if voltage is not None and current is not None:
            power = voltage * current
            formula = "P = VI"
        elif current is not None and resistance is not None:
            power = current**2 * resistance
            formula = "P = I²R"
        elif voltage is not None and resistance is not None:
            power = voltage**2 / resistance
            formula = "P = V²/R"
        else:
            raise ValueError("Provide at least 2 parameters")

        return {
            'solution': power,
            'units': 'W',
            'steps': [
                f"Formula: {formula}",
                f"Power: P = {power:.4f} W"
            ],
            'explanation': 'Electric power calculated from voltage, current, or resistance'
        }

    def _coulombs_law(self, q1: float, q2: float, distance: float) -> Dict:
        """Coulomb's Law: F = k|q₁q₂|/r²"""
        k = self.constants['k']
        force = k * abs(q1 * q2) / distance**2

        return {
            'solution': force,
            'units': 'N',
            'steps': [
                f"Coulomb's Law: F = k|q₁q₂|/r²",
                f"Given: q₁ = {q1} C, q₂ = {q2} C, r = {distance} m",
                f"k = {k} N⋅m²/C²",
                f"Force: F = {force:.4e} N"
            ],
            'explanation': 'Electrostatic force between two point charges'
        }

    def _capacitance(self, charge: float = None, voltage: float = None, capacitance: float = None) -> Dict:
        """Capacitance: Q = CV"""
        if sum(x is None for x in [charge, voltage, capacitance]) != 1:
            raise ValueError("Provide exactly 2 of 3 parameters")

        if charge is None:
            charge = capacitance * voltage
            variable = 'charge'
            value = charge
            units = 'C'
        elif voltage is None:
            voltage = charge / capacitance
            variable = 'voltage'
            value = voltage
            units = 'V'
        else:
            capacitance = charge / voltage
            variable = 'capacitance'
            value = capacitance
            units = 'F'

        return {
            'solution': value,
            'units': units,
            'steps': [
                f"Formula: Q = CV",
                f"Solving for {variable}",
                f"Result: {value:.4e} {units}"
            ],
            'explanation': 'Capacitance relates charge and voltage'
        }

    # Waves
    def _wave_speed(self, frequency: float, wavelength: float) -> Dict:
        """Wave speed: v = fλ"""
        speed = frequency * wavelength
        return {
            'solution': speed,
            'units': 'm/s',
            'steps': [
                f"Formula: v = fλ",
                f"Given: f = {frequency} Hz, λ = {wavelength} m",
                f"Speed: v = {frequency} × {wavelength} = {speed} m/s"
            ],
            'explanation': 'Wave speed is frequency times wavelength'
        }

    def _wave_frequency(self, speed: float, wavelength: float) -> Dict:
        """Calculate frequency: f = v/λ"""
        frequency = speed / wavelength
        return {
            'solution': frequency,
            'units': 'Hz',
            'steps': [
                f"Formula: f = v/λ",
                f"Given: v = {speed} m/s, λ = {wavelength} m",
                f"Frequency: f = {speed}/{wavelength} = {frequency} Hz"
            ],
            'explanation': 'Frequency is wave speed divided by wavelength'
        }

    # Thermodynamics
    def _ideal_gas_law(self, pressure: float = None, volume: float = None,
                      moles: float = None, temperature: float = None) -> Dict:
        """Ideal Gas Law: PV = nRT"""
        R = self.constants['R']

        if sum(x is None for x in [pressure, volume, moles, temperature]) != 1:
            raise ValueError("Provide exactly 3 of 4 parameters")

        if pressure is None:
            pressure = (moles * R * temperature) / volume
            variable = 'pressure'
            value = pressure
            units = 'Pa'
        elif volume is None:
            volume = (moles * R * temperature) / pressure
            variable = 'volume'
            value = volume
            units = 'm³'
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
                f"R = {R} J/(mol⋅K)",
                f"Solving for {variable}",
                f"Result: {value:.4f} {units}"
            ],
            'explanation': 'Ideal Gas Law relates pressure, volume, moles, and temperature'
        }

    def _heat_transfer(self, mass: float, specific_heat: float, temperature_change: float) -> Dict:
        """Heat transfer: Q = mcΔT"""
        heat = mass * specific_heat * temperature_change
        return {
            'solution': heat,
            'units': 'J',
            'steps': [
                f"Formula: Q = mcΔT",
                f"Given: m = {mass} kg, c = {specific_heat} J/(kg⋅K), ΔT = {temperature_change} K",
                f"Heat: Q = {mass} × {specific_heat} × {temperature_change} = {heat} J"
            ],
            'explanation': 'Heat transfer depends on mass, specific heat, and temperature change'
        }
