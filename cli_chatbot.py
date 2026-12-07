"""
🌲 ForestGuard - Terminal AI Chatbot
Interactive command-line assistant for Forest Fire Prediction
BCS508: Environmental Studies & E-Waste Management
"""

import os
import sys
import re
import joblib
import pandas as pd

if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

MODEL_FILE = os.path.join(os.path.dirname(__file__), "forest_guard_model.pkl")

def get_bundle():
    if not os.path.exists(MODEL_FILE):
        print("Training model bundle...")
        import forest_guard_model
        df = forest_guard_model.load_and_preprocess_data()
        forest_guard_model.train_and_evaluate(df)
    return joblib.load(MODEL_FILE)

def predict(pipe, temp, rh, wind, rain, ffmc, dmc, dc, isi, bui, month=8, region="Bejaia"):
    df_in = pd.DataFrame([{
        "temperature": float(temp),
        "rh": float(rh),
        "wind_speed": float(wind),
        "rain": float(rain),
        "ffmc": float(ffmc),
        "dmc": float(dmc),
        "dc": float(dc),
        "isi": float(isi),
        "bui": float(bui),
        "month": int(month),
        "region": str(region)
    }])
    pred = int(pipe.predict(df_in)[0])
    prob = float(pipe.predict_proba(df_in)[0, 1])
    
    if prob < 0.35:
        risk = "Low Risk [GREEN ALERT]"
        adv = "Normal conditions. Moisture content is healthy and ignition risk is minimal."
    elif prob < 0.70:
        risk = "Moderate Risk [AMBER ALERT]"
        adv = "Elevated weather hazard. Restrict burning and activate heightened surveillance."
    else:
        risk = "High Risk [RED ALERT]"
        adv = "CRITICAL WILDFIRE DANGER: High temperature, dry fuels, and winds create severe ignition & spread threat."
        
    return {
        "class": "Fire" if pred == 1 else "Not Fire",
        "prob": prob,
        "risk": risk,
        "advisory": adv
    }

def main():
    bundle = get_bundle()
    pipe = bundle["pipeline"]
    
    print("=" * 70)
    print("🌲 Welcome to ForestGuard AI Chatbot (BCS508)")
    print("Type weather conditions (e.g. '35C, 25% humidity, 20 km/h wind') or 'quit' to exit.")
    print("Type 'preset' to view preset benchmark scenarios.")
    print("=" * 70)
    
    while True:
        try:
            user_input = input("\nYou > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting ForestGuard. Stay safe!")
            break
            
        if not user_input:
            continue
            
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Exiting ForestGuard. Stay safe!")
            break
            
        q = user_input.lower()
        
        if q == "preset":
            print("\n--- Benchmark Presets ---")
            presets = [
                ("1. Wet / Monsoon Day", 22, 85, 10, 15.0, 33.0, 2.5, 8.0, 0.4, 3.0),
                ("2. Warm Afternoon", 30, 55, 16, 0.0, 78.5, 12.0, 42.0, 4.2, 14.5),
                ("3. Critical Heatwave", 39, 22, 25, 0.0, 94.0, 36.0, 145.0, 16.0, 45.0)
            ]
            for name, t, rh, w, r, ffmc, dmc, dc, isi, bui in presets:
                res = predict(pipe, t, rh, w, r, ffmc, dmc, dc, isi, bui)
                print(f"Scenario: {name}")
                print(f"  Result : {res['class']} (Prob: {res['prob']*100:.1f}%) | {res['risk']}")
                print(f"  Advise : {res['advisory']}\n")
            continue
            
        temp_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:°c|c|deg|temp)', q)
        rh_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:%|rh|humidity)', q)
        wind_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:km/?h|wind)', q)
        rain_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:mm|rain)', q)
        
        if temp_match or rh_match or "predict" in q or "risk" in q:
            temp = float(temp_match.group(1)) if temp_match else 30.0
            rh = float(rh_match.group(1)) if rh_match else 50.0
            wind = float(wind_match.group(1)) if wind_match else 15.0
            rain = float(rain_match.group(1)) if rain_match else 0.0
            
            if temp > 33 and rh < 35:
                ffmc, dmc, dc, isi, bui = 91.5, 28.0, 110.0, 11.5, 33.0
            elif temp < 25 or rh > 70 or rain > 5:
                ffmc, dmc, dc, isi, bui = 45.0, 4.0, 15.0, 0.8, 5.0
            else:
                ffmc, dmc, dc, isi, bui = 80.0, 14.0, 45.0, 4.5, 16.0
                
            res = predict(pipe, temp, rh, wind, rain, ffmc, dmc, dc, isi, bui)
            print(f"\n[ForestGuard AI Assessment]")
            print(f"  Weather      : Temp={temp}°C, Humidity={rh}%, Wind={wind}km/h, Rain={rain}mm")
            print(f"  Prediction   : {res['class']} ({res['prob']*100:.1f}% Fire Probability)")
            print(f"  Status       : {res['risk']}")
            print(f"  Action Plan  : {res['advisory']}")
            
        elif "e-waste" in q or "sensor" in q:
            print("\n[ForestGuard BCS508 E-Waste Note]")
            print("  - Use solar micro-harvesting & LiFePO4 to avoid primary battery disposal.")
            print("  - Adopt modular PCB hardware so single sensor failures don't scrap whole nodes.")
            print("  - Follow strict E-Waste (Management) Rules for formal take-back recycling.")
            
        elif "ffmc" in q or "isi" in q:
            print("\n[ForestGuard Technical Note]")
            print("  - FFMC: Fine Fuel Moisture Code (surface twigs/needles flammability; >85 is dangerous).")
            print("  - ISI: Initial Spread Index (wind + FFMC; top predictor with 34% importance).")
            
        else:
            print("\n[ForestGuard AI]")
            print("  You can give me weather stats to check fire risk, e.g.:")
            print("    'Predict fire risk for 36C, 30% humidity, 20 km/h wind, 0mm rain'")
            print("  Or ask about 'FFMC', 'ISI', 'e-waste', or type 'preset'.")

if __name__ == "__main__":
    main()
