from mesa.visualization.modules import CanvasGrid
from mesa.visualization.ModularVisualization import ModularServer
from redistribution_model import RedistributionModel
from donor_agent import DonorAgent
from recipient_agent import RecipientAgent
from transport_agent import TransportAgent

def agent_portrayal(agent):
    if isinstance(agent, DonorAgent):
        return {"Shape": "rect", "Color": "blue", "w": 1, "h": 1, "Layer": 0}
    elif isinstance(agent, RecipientAgent):
        return {"Shape": "rect", "Color": "green", "w": 1, "h": 1, "Layer": 0}
    elif isinstance(agent, TransportAgent):
        return {"Shape": "circle", "Color": "red", "r": 0.5, "Layer": 1}
    return {}

grid = CanvasGrid(agent_portrayal, 20, 20, 500, 500)
server = ModularServer(RedistributionModel, [grid], "Smart Redistribution Simulation", {})
