from mesa import Agent
import numpy as np

class RecipientAgent(Agent):
    def __init__(self, unique_id, model, data, demand_model):
        super().__init__(unique_id, model)
        self.id = data['id']
        self.priority = data['priority']
        self.demand = data['weekly_demand_kg']
        self.location = tuple(map(float, data['location'].split(",")))
        self.demand_model = demand_model

    def step(self):
        predicted = self.demand_model.predict(np.array([[self.priority]]))
        self.demand = predicted[0]
