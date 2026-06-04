import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation


def animate_gradient_descent(positions):

    x_curve = np.linspace(-10, 10, 100)

    y_curve = x_curve ** 2

    y_positions = [x ** 2 for x in positions]

    fig, ax = plt.subplots()

    ax.plot(x_curve, y_curve, label="f(x)=x²")

    line, = ax.plot([], [], marker="o")

    ax.set_title("Gradient Descent Animation")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid()
    ax.legend()

    def update(frame):

        line.set_data(
            positions[:frame + 1],
            y_positions[:frame + 1]
        )

        return line,

    animation = FuncAnimation(
        fig,
        update,
        frames=len(positions),
        interval=500,
        blit=True,
        repeat=False
    )

    plt.show()