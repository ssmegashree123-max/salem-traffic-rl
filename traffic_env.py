import os
import sys
import random

# Force Python to look in this specific folder first
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from traffic_models import TrafficAction, TrafficObservation, TrafficState

class TrafficEnv:
    def __init__(self):
        self.roads = [5, 5, 5, 5, 5]
        self.steps = 0
        self.max_steps = 15

    def reset(self):
        self.roads = [random.randint(2, 10) for _ in range(5)]
        self.steps = 0
        return self.roads

    def step(self, action: int):
        self.steps += 1
        if 0 <= action < 5:
            self.roads[action] = max(0, self.roads[action] - 5)
        for i in range(5):
            self.roads[i] += random.randint(1, 3)

        total_cars = sum(self.roads)
        reward = max(0.0, 1.0 - (total_cars / 50.0))
        done = self.steps >= self.max_steps
        return self.roads, round(reward, 2), done