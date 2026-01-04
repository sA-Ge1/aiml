def hill_climbing(func, start, step_size, max_iterations):
    current_x = start
    current_value = func(current_x)

    for _ in range(max_iterations):
        # Generate neighbors
        left = current_x - step_size
        right = current_x + step_size

        left_value = func(left)
        right_value = func(right)

        # Choose better neighbor
        if left_value > current_value:
            current_x, current_value = left, left_value
        elif right_value > current_value:
            current_x, current_value = right, right_value
        else:
            break  # No improvement → local maximum reached

    return current_x, current_value


# ---- USER INPUT ----
expression = input("Enter function in terms of x (e.g. -(x-3)**2 + 10): ")

# Convert string to function safely
def f(x):
    return eval(expression)

start = float(input("Enter starting x value: "))
step = float(input("Enter step size: "))
iterations = int(input("Enter max iterations: "))

# Run Hill Climbing
x_opt, f_opt = hill_climbing(f, start, step, iterations)

print("\nOptimal solution found:")
print("x =", x_opt)
print("f(x) =", f_opt)
