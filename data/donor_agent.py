from mesa import Agent

class DonorAgent(Agent):
    def __init__(self, unique_id, model, data, food_df):
        super().__init__(unique_id, model)
        self.id = data['id']
        self.name = data['name']
        self.type = data['type']
        self.location = tuple(map(float, data['location'].split(",")))
        self.food_stock = food_df[food_df['donor_id'] == data['id']].to_dict('records')

    def step(self):
        if self.food_stock:
            donation = self.food_stock.pop(0)
            self.model.pending_donations.append(donation)
