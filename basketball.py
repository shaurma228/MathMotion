import math

class BasketballModel:
    def __init__(self, x0=0, y0=0, v0=6.44, alpha=45, g=9.8, dt=0.02, eps=0.001, hoopX = 4.35):
        self.x0 = x0
        self.y0 = y0
        self.v0 = v0
        self.alpha = math.radians(alpha)
        self.g = g
        self.dt = dt
        self.eps = eps
        self.vx0 = v0 * math.cos(self.alpha)
        self.vy0 = v0 * math.sin(self.alpha)
        self.hoopX = hoopX

    def calculate(self):
        x = self.x0
        y = self.y0
        vx = self.vx0
        vy = self.vy0
        trajectory = []

        while y >= 0:
            trajectory.append((x, y))
            x += vx * self.dt
            y += vy * self.dt
            vy -= self.g * self.dt

        length = len(trajectory)
        step_distance = 0
        if length >= 2:
            dx = trajectory[-1][0] - trajectory[-2][0]
            dy = trajectory[-1][1] - trajectory[-2][1]
            step_distance = math.sqrt(dx**2 + dy**2)

        return trajectory, step_distance, x

    def find_dt(self):
        trajectory, step_distance, x = self.calculate()
        while step_distance >= self.eps:
            self.dt /= 2
            trajectory, step_distance, x = self.calculate()

        distance_to_hoop = abs(x - self.hoopX)
        return trajectory, x, distance_to_hoop, step_distance

if __name__ == "__main__":
    model = BasketballModel()
    trajectory, x, distance_to_hoop, step_distance = model.find_dt()
    print("dt used:", model.dt)
    print("Final x position:", x)
    print("Distance to hoop:", distance_to_hoop)
    print("Final step distance:", step_distance)