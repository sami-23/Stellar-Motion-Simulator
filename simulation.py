import numpy as np

class Simulation:
    G = 6.67430e-11  # Gravitational constant

    def __init__(self, bodies, dt, num_steps):
        self.bodies = bodies
        self.dt = dt
        self.num_steps = num_steps
        self.positions = {body.name: [] for body in bodies}

    def compute_gravitational_force(self, body1, body2):
        r_vec = body2.position - body1.position
        distance = np.linalg.norm(r_vec)
        force_magnitude = Simulation.G * body1.mass * body2.mass / distance**2
        force_direction = r_vec / distance
        return force_magnitude * force_direction

    def update_positions(self):
        for body in self.bodies:
            body.position += body.velocity * self.dt
            self.positions[body.name].append(body.position.copy())

    def update_velocities(self, forces):
        for i, body in enumerate(self.bodies):
            total_force = np.sum(forces[i], axis=0)
            acceleration = total_force / body.mass
            body.velocity += acceleration * self.dt

    def run(self):
        for _ in range(self.num_steps):
            forces = []
            for body in self.bodies:
                forces.append([self.compute_gravitational_force(body, other_body) for other_body in self.bodies if other_body != body])
            
            self.update_velocities(forces)
            self.update_positions()