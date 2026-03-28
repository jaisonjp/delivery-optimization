import pandas as pd

# Step 1: Read CSV file
df = pd.read_csv("data/deliveries.csv")

# Step 2: Convert Priority into numeric values
priority_map = {"High": 1, "Medium": 2, "Low": 3}
df["PriorityValue"] = df["Priority"].map(priority_map)

# Step 3: Sort by Priority and Distance
df = df.sort_values(by=["PriorityValue", "Distance"])

# Step 4: Create 3 delivery agents
delivery_agents = {
    "Agent_1": {"locations": [], "total_distance": 0},
    "Agent_2": {"locations": [], "total_distance": 0},
    "Agent_3": {"locations": [], "total_distance": 0}
}

# Step 5: Assign deliveries (Greedy approach)
for index, row in df.iterrows():
    # Find agent with minimum distance
    selected_agent = min(delivery_agents, key=lambda x: delivery_agents[x]["total_distance"])
    
    # Assign delivery
    delivery_agents[selected_agent]["locations"].append(row["LocationID"])
    delivery_agents[selected_agent]["total_distance"] += row["Distance"]

# Step 6: Print results
print("\nDelivery Plan:\n")
for agent, details in delivery_agents.items():
    print(agent)
    print("Locations:", details["locations"])
    print("Total Distance:", details["total_distance"])
    print("-" * 30)

# Step 7: Save output to CSV
output_list = []

for agent, details in delivery_agents.items():
    for loc in details["locations"]:
        output_list.append({
            "Agent": agent,
            "LocationID": loc,
            "TotalDistance": details["total_distance"]
        })

output_df = pd.DataFrame(output_list)
output_df.to_csv("output/delivery_plan.csv", index=False)

print("\nOutput saved to output/delivery_plan.csv")