import matplotlib.pyplot as plt
import time

print(''' 
    EQUATION 1 
----------------''')
usin1_x = int(input("Enter coefficient of x: "))
opp1 = input("Enter operator (+/-): ")
usin1_y = int(input("Enter coefficient of y: "))
cons1 = int(input("Enter constant: "))

print(f"Your equation: {usin1_x}x {opp1} {usin1_y}y = {cons1}")

# Solving for y in terms of x for Equation 1
x1 = 2
x2 = 1
if opp1 == "+":
    y1 = (cons1 - usin1_x * x1) / usin1_y
    y2 = (cons1 - usin1_x * x2) / usin1_y
else:
    y1 = (cons1 + usin1_x * x1) / usin1_y
    y2 = (cons1 + usin1_x * x2) / usin1_y

# Second equation
print(''' 
    EQUATION 2 
----------------''')
usin2_x = int(input("Enter coefficient of x: "))
opp2 = input("Enter operator (+/-): ")
usin2_y = int(input("Enter coefficient of y: "))
cons2 = int(input("Enter constant: "))

print(f"Your equation: {usin2_x}x {opp2} {usin2_y}y = {cons2}")

# Solving for y in terms of x for Equation 2
ey1 = 2
ey2 = 1
if opp2 == "+":
    ex1 = (cons2 - usin2_x * ey1) / usin2_y
    ex2 = (cons2 - usin2_x * ey2) / usin2_y
else:
    ex1 = (cons2 + usin2_x * ey1) / usin2_y
    ex2 = (cons2 + usin2_x * ey2) / usin2_y

# Display values
time.sleep(1)
print("Printing value chart....")
time.sleep(1)
print(f'''
    EQUATION 1
-----------------------
  x | {x1}  | {x2}     
  y | {y1:.2f}  | {y2:.2f}  ''')

time.sleep(2)
print(f'''
    EQUATION 2
-----------------------
  x | {x1}  | {x2}     
  y | {ex1:.2f} | {ex2:.2f}  ''')

# Wait for user input to show the graph
while True:
    a = input("Press Enter to show chart:")
    if a == "":
        break
    else:
        continue

# Plotting the graph
kx = [x1, x2]
ky = [y1, y2]
plt.plot(kx, ky, label="Equation 1",color="red")


sx = [x1, x2]  # Keep consistent x values for Equation 2
sy = [ex1, ex2]
plt.plot(sx, sy, label="Equation 2")

plt.xlabel("x axis")
plt.ylabel("y axis")

# Detect line relationship (collinear, parallel, or intersecting)
if usin1_x / usin2_x == usin1_y / usin2_y and cons1 / cons2 == usin1_x / usin2_x:
    plt.title("Collinear lines")
elif usin1_x / usin2_x != usin1_y / usin2_y:
    plt.title("Intersecting lines")
else:
    plt.title("Parallel lines")

plt.legend()
plt.grid(True)
plt.show()