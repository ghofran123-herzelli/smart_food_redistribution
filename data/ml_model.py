from sklearn.linear_model import LinearRegression

def train_demand_model(recipients_df):
    X = recipients_df[["priority"]]
    y = recipients_df["weekly_demand_kg"]
    model = LinearRegression()
    model.fit(X, y)
    return model
