import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

class Visualization:
    def __init__(self, bodies, positions):
        self.bodies = bodies
        self.positions = positions
        self.fig = plt.figure()
        self.ax = self.fig.add_subplot(111, projection='3d')
        self.lines = {body.name: self.ax.plot([], [], [], label=body.name)[0] for body in bodies}

    def update(self, num):
        for body in self.bodies:
            pos = np.array(self.positions[body.name])
            self.lines[body.name].set_data(pos[:num, 0], pos[:num, 1])
            self.lines[body.name].set_3d_properties(pos[:num, 2])
        return self.lines.values()

    def animate(self):
        ani = FuncAnimation(self.fig, self.update, frames=len(self.positions[self.bodies[0].name]), interval=50, blit=True)
        plt.legend()
        plt.show()