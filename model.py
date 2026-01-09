# model.py
def predict_sales(tv, radio, newspaper):
    # Simple formula for demo
    prediction = (tv * 0.5) + (radio * 0.3) + (newspaper * 0.2)
    return round(prediction, 2)
