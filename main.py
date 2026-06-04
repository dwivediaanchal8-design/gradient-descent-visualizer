from gradient_descent import gradient_descent
from visualizer import animate_gradient_descent

positions = gradient_descent(
    start_x=8,
    learning_rate=0.1,
    iterations=20
)

animate_gradient_descent(positions)