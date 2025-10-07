import math

class BasketballModel:
    def __init__(self, x0, y0, v0, alpha, g, dt, eps, basket_x, time):
        self.x0 = x0
        self.y0 = y0
        self.v0 = v0
        self.alpha = math.radians(alpha)
        self.g = g
        self.dt = dt
        self.eps = eps
        self.vx0 = v0 * math.cos(self.alpha)
        self.vy0 = v0 * math.sin(self.alpha)
        self.basket_x = basket_x
        self.time = time

    def calculate(self):
        x = self.x0
        y = self.y0
        vy = self.vy0

        t = 0
        while t < self.time:
            x += self.vx0 * self.dt
            y += vy * self.dt
            vy -= self.g * self.dt
            t += self.dt

        return x, y, vy

    def find_dt(self):
        old_x = self.basket_x
        x, y, vy = self.calculate()
        while abs(old_x - x) > self.eps:
            old_x = x
            self.dt /= 2
            x, y, vy = self.calculate()

        return self.dt


if __name__ == "__main__":
    model = BasketballModel(0, 0, 6.44, 45, 9.8, 0.1, 0.001, 4.225, 1)
    optimal_dt = model.find_dt()
    print(optimal_dt)