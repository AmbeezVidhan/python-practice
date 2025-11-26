from sklearn.ensemble import RandomForestClassifier
import pandas as pd

def train_model(data):
    X = data[['feature1', 'feature2']]  # Replace with actual features
    y = data['label']
    model = RandomForestClassifier()
    model.fit(X, y)
    return model

def predict(model, input_data):
    return model.predict([input_data])
