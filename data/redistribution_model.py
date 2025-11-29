from mesa import Model
from mesa.time import RandomActivation
from mesa.space import MultiGrid
import pandas as pd
import random

from donor_agent import DonorAgent
from recipient_agent import RecipientAgent
from transport_agent import TransportAgent
from ml_model import train_demand_model

class RedistributionModel(Model):
    def __init__(self):
        self.grid = MultiGrid(20, 20, True)
        self.schedule = RandomActivation(self)
        self.pending_donations = []

        donors_df = pd.read_csv("data/donor_agents.csv")
        recipients_df = pd.read_csv("data/recipient_agents.csv")
        transporters_df = pd.read_csv("data/transport_agents.csv")
        food_df = pd.read_csv("data/food_items.csv")

        self.demand_model = train_demand_model(recipients_df)

        for _, row in donors_df.iterrows():
            agent = DonorAgent(row['id'], self, row, food_df)
            self.schedule.add(agent)
            self.grid.place_agent(agent, (random.randint(0, 19), random.randint(0, 19)))

        for _, row in recipients_df.iterrows():
            agent = RecipientAgent(row['id'], self, row, self.demand_model)
            self.schedule.add(agent)
            self.grid.place_agent(agent, (random.randint(0, 19), random.randint(0, 19)))

        for _, row in transporters_df.iterrows():
            agent = TransportAgent(row['id'], self, row)
            self.schedule.add(agent)
            self.grid.place_agent(agent, (random.randint(0, 19), random.randint(0, 19)))

    def step(self):
        self.schedule.step()
