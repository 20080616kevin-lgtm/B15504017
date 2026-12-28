from dataclasses import dataclass
import numpy as np
from physics import acceleration

@dataclass
class PitchParameters:
    speed: float = 40.0
    launch_angle_deg: float = -2.0
    initial_height: float = 1.8
    mass: float = 0.145
    radius: float = 0.0366
    air_density: float = 1.20
    drag_coefficient: float = 0.35
    spin_rpm: float = 1800.0
    spin_axis: tuple = (0.0, -1.0, 0.0)
    dt: float = 0.001
    max_time: float = 1.0

def initial_state(p):
    a = np.deg2rad(p.launch_angle_deg)
    v = np.array([p.speed*np.cos(a), 0.0, p.speed*np.sin(a)])
    axis = np.asarray(p.spin_axis, dtype=float)
    if np.linalg.norm(axis): axis = axis / np.linalg.norm(axis)
    omega = axis * (p.spin_rpm * 2*np.pi/60)
    return np.array([0.0, 0.0, p.initial_height, *v]), omega

def derivative(state, p, omega, drag, magnus):
    v = state[3:6]
    a = acceleration(v, p.mass, p.air_density, p.drag_coefficient,
                     np.pi*p.radius**2, omega, p.radius, drag, magnus)
    return np.array([*v, *a])

def rk4_step(y, dt, p, omega, drag, magnus):
    f = lambda s: derivative(s, p, omega, drag, magnus)
    k1=f(y); k2=f(y+dt*k1/2); k3=f(y+dt*k2/2); k4=f(y+dt*k3)
    return y + dt*(k1+2*k2+2*k3+k4)/6

def simulate(p=None, use_drag=True, use_magnus=True):
    p = p or PitchParameters()
    state, omega = initial_state(p)
    times, states, t = [0.0], [state.copy()], 0.0
    while t < p.max_time and state[2] > 0:
        dt = min(p.dt, p.max_time-t)
        previous = state.copy()
        state = rk4_step(state, dt, p, omega, use_drag, use_magnus)
        t += dt
        if state[2] <= 0:
            frac = previous[2] / (previous[2]-state[2])
            state = previous + frac*(state-previous)
            t = times[-1] + frac*dt
            times.append(t); states.append(state.copy()); break
        times.append(t); states.append(state.copy())
    return np.asarray(times), np.asarray(states)

def summarize(times, states):
    pos, vel = states[:,:3], states[:,3:6]
    return {
      'flight_time_s': float(times[-1]),
      'horizontal_displacement_m': float(np.linalg.norm(pos[-1,:2]-pos[0,:2])),
      'lateral_displacement_m': float(pos[-1,1]),
      'maximum_height_m': float(np.max(pos[:,2])),
      'final_speed_m_s': float(np.linalg.norm(vel[-1])),
      'landing_x_m': float(pos[-1,0]), 'landing_y_m': float(pos[-1,1])}
