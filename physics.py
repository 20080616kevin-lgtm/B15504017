import numpy as np
G = 9.80665

def gravity_force(mass):
    return np.array([0.0, 0.0, -mass * G])

def drag_force(v, rho, cd, area):
    speed = np.linalg.norm(v)
    return np.zeros(3) if speed == 0 else -0.5 * rho * cd * area * speed * v

def magnus_force(v, omega, rho, area, radius, lift_slope=1.5, lift_limit=0.60):
    speed, spin = np.linalg.norm(v), np.linalg.norm(omega)
    direction = np.cross(omega, v)
    norm = np.linalg.norm(direction)
    if speed == 0 or spin == 0 or norm == 0:
        return np.zeros(3)
    spin_parameter = radius * spin / speed
    cl = min(lift_slope * spin_parameter, lift_limit)
    return 0.5 * rho * area * cl * speed**2 * direction / norm

def acceleration(v, mass, rho, cd, area, omega, radius, use_drag=True, use_magnus=True):
    force = gravity_force(mass)
    if use_drag:
        force += drag_force(v, rho, cd, area)
    if use_magnus:
        force += magnus_force(v, omega, rho, area, radius)
    return force / mass
