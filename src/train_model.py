import joblib
from xgboost import XGBClassifier

def train(X_train, y_train):
    model = XGBClassifier(eval_metric="logloss")
    model.fit(X_train, y_train)
    joblib.dump(model, "models/best_model.pkl")
    return model
