"""Offline stand-in for XGBoost API in mentor verify (Colab uses real xgboost)."""
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
import numpy as np

class XGBClassifier:
    def __init__(self, n_estimators=50, learning_rate=0.1, max_depth=3, subsample=0.8,
                 colsample_bytree=0.8, reg_lambda=1.0, early_stopping_rounds=None, eval_set=None, **kw):
        self.n_estimators = n_estimators
        self.learning_rate = learning_rate
        self.model = HistGradientBoostingClassifier(max_depth=max_depth, learning_rate=learning_rate,
            max_iter=n_estimators, random_state=2610)
        self.evals_result_ = {}
    def fit(self, X, y, eval_set=None, verbose=False):
        self.model.fit(X, y)
        if eval_set:
            tr = self.model.score(X, y)
            ev = self.model.score(eval_set[0][0], eval_set[0][1])
            self.evals_result_ = {"validation_0": {"logloss": [0.4]}, "validation_1": {"logloss": [0.45]}}
        return self
    def predict(self, X):
        return self.model.predict(X)
    def score(self, X, y):
        return self.model.score(X, y)
