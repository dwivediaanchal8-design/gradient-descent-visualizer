from functions import derivative

def gradient_descent(start_x, learning_rate, iterations):

    x = start_x

    positions = [x]

    for i in range(iterations):

        grad = derivative(x)

        x = x - learning_rate * grad

        positions.append(x)

        print(f"Step {i+1}: x = {x}")

    return positions