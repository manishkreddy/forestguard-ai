"""
ForestGuard - AI-Based Forest Fire Prediction and Early Warning System
BCS508: Environmental Studies and E-Waste Management
Model Training and Export Pipeline
"""

import warnings
warnings.filterwarnings("ignore")

import os
import sys
import joblib
import numpy as np
import pandas as pd

if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
from ucimlrepo import fetch_ucirepo

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    classification_report, confusion_matrix, roc_auc_score
)

RANDOM_STATE = 42
np.random.seed(RANDOM_STATE)

def load_and_preprocess_data():
    print("⏳ Downloading Algerian Forest Fires dataset from UCI ML Repository...")
    forest_fire_data = fetch_ucirepo(id=547)
    
    X_raw = forest_fire_data.data.features.copy()
    y_raw = forest_fire_data.data.targets.copy()
    
    df = X_raw.copy()
    target_col = y_raw.columns[0]
    df["Classes"] = y_raw[target_col].astype(str).str.strip()
    
    # Standardize column names
    rename_map = {
        "Temperature": "temperature",
        " RH": "rh",
        " Ws": "wind_speed",
        "Rain ": "rain",
        "FFMC": "ffmc",
        "DMC": "dmc",
        "DC": "dc",
        "ISI": "isi",
        "BUI": "bui",
        "FWI": "fwi",
        "Classes": "fire_class"
    }
    df = df.rename(columns=rename_map)
    
    # Clean target
    df["fire_class"] = df["fire_class"].str.lower().str.replace(" ", "", regex=False)
    df = df[df["fire_class"] != "nan"].copy()
    df["target"] = df["fire_class"].map({"fire": 1, "notfire": 0})
    
    # Convert numeric columns
    numeric_cols = [
        "day", "month", "year", "temperature", "rh", "wind_speed", "rain",
        "ffmc", "dmc", "dc", "isi", "bui", "fwi"
    ]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            
    df = df.dropna(subset=["target"]).reset_index(drop=True)
    print(f"✅ Data cleaned. Shape: {df.shape}. Fire: {(df['target'] == 1).sum()}, Not Fire: {(df['target'] == 0).sum()}")
    return df

def train_and_evaluate(df):
    feature_cols = [
        "temperature", "rh", "wind_speed", "rain",
        "ffmc", "dmc", "dc", "isi", "bui",
        "month", "region"
    ]
    
    X = df[feature_cols].copy()
    y = df["target"].copy()
    
    categorical_features = ["region"]
    numeric_features = [c for c in feature_cols if c not in categorical_features]
    
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler())
            ]), numeric_features),
            ("cat", Pipeline([
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("onehot", OneHotEncoder(handle_unknown="ignore"))
            ]), categorical_features)
        ]
    )
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.20,
        stratify=y,
        random_state=RANDOM_STATE
    )
    
    models = {
        "Logistic Regression": LogisticRegression(
            max_iter=2000,
            random_state=RANDOM_STATE
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=300,
            max_depth=8,
            min_samples_leaf=2,
            random_state=RANDOM_STATE,
            class_weight="balanced"
        ),
        "Gradient Boosting": GradientBoostingClassifier(
            n_estimators=150,
            learning_rate=0.05,
            max_depth=2,
            random_state=RANDOM_STATE
        )
    }
    
    results = []
    pipelines = {}
    
    print("\n--- Model Training & Comparison ---")
    for name, model in models.items():
        pipe = Pipeline([
            ("preprocessor", preprocessor),
            ("model", model)
        ])
        pipe.fit(X_train, y_train)
        
        pred = pipe.predict(X_test)
        prob = pipe.predict_proba(X_test)[:, 1]
        
        acc = accuracy_score(y_test, pred)
        prec = precision_score(y_test, pred, zero_division=0)
        rec = recall_score(y_test, pred, zero_division=0)
        f1 = f1_score(y_test, pred, zero_division=0)
        roc = roc_auc_score(y_test, prob)
        
        results.append({
            "Model": name,
            "Accuracy": acc,
            "Precision": prec,
            "Recall": rec,
            "F1": f1,
            "ROC-AUC": roc
        })
        pipelines[name] = pipe
        print(f"[{name}] Acc: {acc:.3f} | Prec: {prec:.3f} | Recall: {rec:.3f} | F1: {f1:.3f} | ROC-AUC: {roc:.3f}")
        
    results_df = pd.DataFrame(results).sort_values("F1", ascending=False)
    best_model_name = results_df.iloc[0]["Model"]
    best_model = pipelines[best_model_name]
    print(f"\n🏆 Selected Best Prototype Model: {best_model_name}")
    
    # 5-fold cross validation
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    cv_scores = cross_val_score(best_model, X, y, cv=cv, scoring="f1")
    print(f"5-Fold CV F1 Scores: {np.round(cv_scores, 3)}")
    print(f"Mean CV F1: {cv_scores.mean():.3f} +/- {cv_scores.std():.3f}")
    
    # Feature importance
    rf_model = best_model.named_steps["model"]
    if hasattr(rf_model, "feature_importances_"):
        ohe_cols = list(best_model.named_steps["preprocessor"].named_transformers_["cat"].named_steps["onehot"].get_feature_names_out(categorical_features))
        all_features = numeric_features + ohe_cols
        importances = pd.Series(rf_model.feature_importances_, index=all_features).sort_values(ascending=False)
        print("\n--- Top Feature Importances ---")
        for feat, imp in importances.items():
            print(f"  {feat:15s}: {imp:.4f}")
    
    # Save model and clean data
    model_path = os.path.join(os.path.dirname(__file__), "forest_guard_model.pkl")
    data_path = os.path.join(os.path.dirname(__file__), "algerian_forest_fires_cleaned.csv")
    
    joblib.dump({
        "pipeline": best_model,
        "feature_cols": feature_cols,
        "results_df": results_df,
        "best_model_name": best_model_name
    }, model_path)
    df.to_csv(data_path, index=False)
    print(f"\n💾 Model successfully saved to: {model_path}")
    print(f"💾 Cleaned dataset saved to: {data_path}")
    return best_model

def predict_fire_risk(model_bundle, temp, rh, wind_speed, rain, ffmc, dmc, dc, isi, bui, month=8, region="Bejaia"):
    if isinstance(model_bundle, dict):
        pipe = model_bundle["pipeline"]
    else:
        pipe = model_bundle
        
    input_data = pd.DataFrame([{
        "temperature": float(temp),
        "rh": float(rh),
        "wind_speed": float(wind_speed),
        "rain": float(rain),
        "ffmc": float(ffmc),
        "dmc": float(dmc),
        "dc": float(dc),
        "isi": float(isi),
        "bui": float(bui),
        "month": int(month),
        "region": str(region)
    }])
    
    pred_class = int(pipe.predict(input_data)[0])
    prob = float(pipe.predict_proba(input_data)[0, 1])
    
    # Multi-tier risk level
    if prob < 0.35:
        risk_level = "Low"
        color = "Green"
        advisory = "Normal conditions. Forest fire risk is low. Maintain regular monitoring."
    elif prob < 0.70:
        risk_level = "Moderate"
        color = "Yellow / Orange"
        advisory = "Elevated fire weather conditions. Restrict campfires and open burning. Heighten watchtower alertness."
    else:
        risk_level = "High"
        color = "Red"
        advisory = "CRITICAL ALERT: Severe forest fire conditions! Mobilize fire suppression teams and aerial monitoring."
        
    return {
        "prediction": "Fire" if pred_class == 1 else "Not Fire",
        "fire_probability": prob,
        "risk_level": risk_level,
        "alert_color": color,
        "advisory": advisory
    }

if __name__ == "__main__":
    df = load_and_preprocess_data()
    best_pipe = train_and_evaluate(df)
    
    # Test cases
    print("\n--- Test Prediction Scenarios ---")
    scenarios = [
        {"name": "Low Risk (Cool & Rainy)", "temp": 22, "rh": 85, "wind_speed": 10, "rain": 12.0, "ffmc": 35.0, "dmc": 2.5, "dc": 8.0, "isi": 0.3, "bui": 3.0, "month": 6, "region": "Bejaia"},
        {"name": "Moderate Risk (Warm & Dry)", "temp": 30, "rh": 55, "wind_speed": 16, "rain": 0.0, "ffmc": 78.0, "dmc": 12.0, "dc": 40.0, "isi": 4.5, "bui": 15.0, "month": 7, "region": "Sidi-Bel-Abbes"},
        {"name": "High Risk (Heatwave & Gale)", "temp": 39, "rh": 25, "wind_speed": 24, "rain": 0.0, "ffmc": 93.5, "dmc": 35.0, "dc": 140.0, "isi": 15.2, "bui": 42.0, "month": 8, "region": "Bejaia"}
    ]
    
    for sc in scenarios:
        res = predict_fire_risk(best_pipe, sc["temp"], sc["rh"], sc["wind_speed"], sc["rain"], sc["ffmc"], sc["dmc"], sc["dc"], sc["isi"], sc["bui"], sc["month"], sc["region"])
        print(f"\nScenario: {sc['name']}")
        print(f"  Prediction: {res['prediction']} (Prob: {res['fire_probability']*100:.1f}%)")
        print(f"  Risk Level: {res['risk_level']} [{res['alert_color']}]")
        print(f"  Advisory  : {res['advisory']}")
