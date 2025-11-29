import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

# Initialize Faker and set seed for reproducibility
fake = Faker('fr_FR')  # French locale for Tunisian names
random.seed(42)
Faker.seed(42)

# Constants
NUM_DONORS = 30
NUM_RECIPIENTS = 15
NUM_TRANSPORTERS = 10
NUM_FOOD_ITEMS = 200
NUM_CONSTRAINTS = 5
NUM_ROUTES = 50

# Tunis bounding box coordinates (approximate)
TUNIS_LAT_RANGE = (36.7, 36.9)
TUNIS_LON_RANGE = (10.1, 10.3)

# ==============================================
# 1. Generate Donor Agents (supermarkets/restaurants/households)
# ==============================================
donor_types = ['supermarket']*10 + ['restaurant']*15 + ['household']*5
donors = []
for i in range(1, NUM_DONORS+1):
    donors.append({
        'id': f"D{i}",
        'name': fake.company() if donor_types[i-1] != 'household' else f"Household_{i}",
        'type': donor_types[i-1],
        'location': f"{random.uniform(*TUNIS_LAT_RANGE):.6f},{random.uniform(*TUNIS_LON_RANGE):.6f}",
        'avg_donation_kg_week': random.randint(10, 200) if donor_types[i-1] != 'household' else random.randint(5, 20),
        'donation_frequency': random.randint(1, 7)
    })

donor_df = pd.DataFrame(donors)
donor_df.to_csv('donor_agents.csv', index=False)

# ==============================================
# 2. Generate Recipient Agents (food banks/shelters)
# ==============================================
recipient_types = ['food_bank']*10 + ['shelter']*5
recipients = []
for i in range(1, NUM_RECIPIENTS+1):
    recipients.append({
        'id': f"R{i}",
        'name': f"{fake.city()} {random.choice(['Food Bank', 'Community Center', 'Shelter'])}",
        'type': recipient_types[i-1],
        'location': f"{random.uniform(*TUNIS_LAT_RANGE):.6f},{random.uniform(*TUNIS_LON_RANGE):.6f}",
        'weekly_demand_kg': random.randint(50, 300),
        'priority': random.randint(1, 5),
        'accepted_food_types': random.choice(["vegetables,dairy", "canned,grains", "prepared_meals,bakery"])
    })

recipient_df = pd.DataFrame(recipients)
recipient_df.to_csv('recipient_agents.csv', index=False)

# ==============================================
# 3. Generate Transport Agents
# ==============================================
vehicle_types = ['refrigerated_van']*4 + ['pickup_truck']*3 + ['motorcycle']*3
transporters = []
for i in range(1, NUM_TRANSPORTERS+1):
    base_loc = random.choice(donor_df['location'].tolist())
    transporters.append({
        'id': f"T{i}",
        'vehicle_type': vehicle_types[i-1],
        'capacity_kg': 200 if vehicle_types[i-1] == 'refrigerated_van' else (100 if vehicle_types[i-1] == 'pickup_truck' else 20),
        'base_location': base_loc,
        'cost_per_km': round(random.uniform(0.1, 0.5), 2),
        'speed_kmh': random.choice([40, 50, 60]),
        'perishable_allowed': vehicle_types[i-1] == 'refrigerated_van'
    })

transporter_df = pd.DataFrame(transporters)
transporter_df.to_csv('transport_agents.csv', index=False)

# ==============================================
# 4. Generate Food Items
# ==============================================
food_categories = {
    'vegetables': (5, 50, True),
    'dairy': (1, 20, True),
    'meat': (1, 15, True),
    'bakery': (1, 30, True),
    'canned': (10, 50, False),
    'prepared_meals': (5, 25, True)
}

food_items = []
for i in range(1, NUM_FOOD_ITEMS+1):
    food_type = random.choice(list(food_categories.keys()))
    min_qty, max_qty, is_perishable = food_categories[food_type]
    expiry_days = random.randint(1, 7) if is_perishable else random.randint(30, 365)
    
    food_items.append({
        'id': f"F{i}",
        'donor_id': random.choice(donor_df['id'].tolist()),
        'type': food_type,
        'quantity_kg': random.randint(min_qty, max_qty),
        'expiry_date': (datetime.now() + timedelta(days=expiry_days)).strftime('%Y-%m-%d'),
        'is_perishable': is_perishable
    })

food_df = pd.DataFrame(food_items)
food_df.to_csv('food_items.csv', index=False)

# ==============================================
# 5. Generate Optimization Constraints
# ==============================================
constraints = [
    {'constraint_id': 'C1', 'type': 'max_distance_km', 'value': 50, 'description': 'Max donor-to-recipient distance'},
    {'constraint_id': 'C2', 'type': 'max_perishable_time_hrs', 'value': 48, 'description': 'Max transit time for perishables'},
    {'constraint_id': 'C3', 'type': 'min_vehicle_capacity', 'value': 20, 'description': 'Min load to justify dispatch'},
    {'constraint_id': 'C4', 'type': 'max_cost_per_kg', 'value': 0.15, 'description': 'Max transportation cost per kg'},
    {'constraint_id': 'C5', 'type': 'priority_threshold', 'value': 3, 'description': 'Min priority for urgent deliveries'}
]

constraint_df = pd.DataFrame(constraints)
constraint_df.to_csv('optimization_constraints.csv', index=False)

# ==============================================
# 6. Generate Delivery Routes (Post-Optimization)
# ==============================================
routes = []
for i in range(1, NUM_ROUTES+1):
    num_donors = random.randint(1, 3)
    num_recipients = random.randint(1, 2)
    
    routes.append({
        'route_id': f"RT{i}",
        'transporter_id': random.choice(transporter_df['id'].tolist()),
        'donor_ids': ",".join(random.sample(donor_df['id'].tolist(), num_donors)),
        'recipient_ids': ",".join(random.sample(recipient_df['id'].tolist(), num_recipients)),
        'total_distance_km': round(random.uniform(5, 100), 1),
        'estimated_time_hrs': round(random.uniform(0.5, 3.0), 1),
        'status': random.choice(['completed', 'in_progress', 'pending'])
    })

route_df = pd.DataFrame(routes)
route_df.to_csv('delivery_routes.csv', index=False)

print("Datasets generated successfully!")