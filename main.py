import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

from celestial_objects import CelestialBody
from visualization import Visualization
from simulation import Simulation

def main():
    # Initialize celestial bodies
    sun = CelestialBody('Sun', 1.989e30, np.array([0, 0, 0]), np.array([0, 0, 0]))
    earth = CelestialBody('Earth', 5.972e24, np.array([1.496e11, 0, 0]), np.array([0, 29.78e3, 0]))
    moon = CelestialBody('Moon', 7.34767309e22, np.array([1.496e11 + 3.844e8, 0, 0]), np.array([0, 29.78e3 + 1.022e3, 0]))

    bodies = [sun, earth, moon]

    # Set up simulation parameters
    simulation = Simulation(bodies, dt=3600, num_steps=1000)

    # Run the simulation
    simulation.run()

    # Set up visualization
    visualization = Visualization(bodies, simulation.positions)
    visualization.animate()

if __name__ == '__main__':
    main()