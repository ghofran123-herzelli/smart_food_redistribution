from mesa import Agent
from recipient_agent import RecipientAgent

class TransportAgent(Agent):
    def __init__(self, unique_id, model, data):
        super().__init__(unique_id, model)
        self.capacity = data['capacity_kg']
        self.location = tuple(map(float, data['base_location'].split(",")))

    def step(self):
        if self.model.pending_donations:
            donation = self.model.pending_donations.pop(0)
            recipients = [a for a in self.model.schedule.agents if isinstance(a, RecipientAgent) and a.demand > 0]
            if recipients:
                chosen = min(recipients, key=lambda r: r.priority)
                chosen.demand -= min(chosen.demand, donation['quantity_kg'])
