---
title: ForestGuard AI — Wildfire Prediction Matrix
emoji: 🌲
colorFrom: green
colorTo: blue
sdk: streamlit
sdk_version: 1.67.0
app_file: app.py
pinned: false
license: mit
---

# 🌲 ForestGuard AI — Wildfire Prediction & Live Heat Hazard Command Center

**Course:** BCS508 – Environmental Studies and E-Waste Management  
**Problem:** Forest Fire Prediction & Geospatial Early Warning Classification  
**Technology:** Artificial Intelligence (AI) • Machine Learning (Random Forest) • Leaflet Geospatial Heatmap • Streamlit • Conversational UI  

---

## 🌐 Instant Online Access & Cloud Hosting

### 1. Live Public Tunnel URL (Active Now)
The application is currently live and accessible globally:
👉 **[Open Live ForestGuard AI](https://026b20a32548d46d-117-221-110-127.serveousercontent.com)**  
*(Backup link: https://b0e48a8fd58d2e.app.lhr.life)*

### 2. Permanent 24/7 Hosting on Hugging Face Spaces (Free — 2 Minutes, No CLI Required)
Hugging Face Spaces natively hosts Streamlit applications with free 24/7 uptime:
1. Go to **[huggingface.co/new-space](https://huggingface.co/new-space)** (create a free account if you don't have one).
2. Enter Space Name: `forestguard-ai`.
3. Select **Streamlit** as the Space SDK.
4. Choose **Public** and click **Create Space**.
5. Click **Files** -> **Upload files**, then drag & drop the files from [`ForestGuard_AI_Deploy.zip`](./ForestGuard_AI_Deploy.zip) (specifically: `app.py`, `forest_guard_model.py`, `forest_guard_model.pkl`, `algerian_forest_fires_cleaned.csv`, `requirements.txt`, `README.md`).
6. Click **Commit changes** — Hugging Face will automatically build and launch your app at `https://huggingface.co/spaces/<your-username>/forestguard-ai` forever!

### 3. Permanent 24/7 Hosting on Streamlit Community Cloud
1. Upload this folder to a GitHub repository (e.g. `github.com/<your-username>/forestguard-ai`).
2. Go to **[share.streamlit.io](https://share.streamlit.io)** and log in with GitHub.
3. Select your repository, set the main file path to `app.py`, and click **Deploy**.
4. Your app will be live at `https://<your-app-name>.streamlit.app` with automated continuous deployment on every git commit.

---

## 📂 Project Architecture & Assets

| File | Description |
| :--- | :--- |
| **`app.py`** | **Futuristic Cyberpunk Web Command Center** featuring live Leaflet CartoDB heat threat map, real-time weather sliders, AI chatbot, metrics dashboard, and e-waste guide. |
| **`ForestGuard_AI_Forest_Fire_Prediction.ipynb`** | **Complete & Uncorrupted Jupyter Notebook** containing all 18 sections: data ingestion, cleaning, EDA, model comparisons (Logistic Regression, Random Forest, Gradient Boosting), 5-fold cross-validation, feature importance, risk classification function, test scenarios, and BCS508 environmental/e-waste notes. |
| **`forest_guard_model.py`** | Standalone Python training pipeline that downloads UCI data, cleans, trains models, evaluates metrics, and exports artifacts. |
| **`forest_guard_model.pkl`** | Serialized pre-trained Random Forest model pipeline bundle (`n=300`, `max_depth=8`). |
| **`algerian_forest_fires_cleaned.csv`** | Standardized dataset (243 observations, 16 features). |
| **`cli_chatbot.py`** | Terminal-based conversational AI assistant for instant command-line predictions and queries. |
| **`Dockerfile`** | Container specification for cloud container platforms (Render, Railway, Fly.io). |
| **`requirements.txt`** | Dependency manifest (`streamlit`, `scikit-learn`, `pandas`, `numpy`, `matplotlib`, `seaborn`, `joblib`, `ucimlrepo`). |
| **`run_online.bat`** | One-click Windows batch launcher to start Streamlit and the public tunnel locally. |
| **`ForestGuard_AI_Deploy.zip`** | Pre-packaged deployment archive ready for 1-click cloud upload. |

---

## 🌟 Interactive Modules in the Web App

1. **🗺️ Live Tactical Heat & Fire Map:**
   - Real-time geospatial heat threat visualization on **CartoDB Dark Matter** satellite tiles.
   - Live color-coded sectors that dynamically update as sliders move:
     * 🟢 **Green (Low Threat, < 35%)**
     * 🟡 **Amber (Moderate Threat, 35% - 70%)**
     * 🔴 **Crimson Red (Critical Red Alert, > 70%)**
   - Dynamic thermal heat dissipation rings scaling with wildfire ignition probability.
   - Interactive popups with live micro-climate sensor telemetry (Temp, RH, Wind, Rain, FFMC, ISI).
   - Multi-district coverage: **Béjaïa (Atlas & Mediterranean Coast)** and **Sidi Bel-Abbès (Interior High Plateau)**.

2. **🎛️ Holographic Weather Simulator:**
   - Meteorological sliders (Temperature, Humidity, Wind Velocity, Rainfall).
   - Canadian Fire Weather fuel moisture codes (FFMC, DMC, DC, ISI, BUI).
   - 1-Click tactical presets (*Calm Monsoon*, *Dry Afternoon*, *Arid Heatwave*).
   - Real-time DEFCON early warning HUD and incident command response directives.
   - Integrated live inline sector threat map.

3. **🤖 Neural Early Warning Chatbot:**
   - Natural language conversational assistant powered by the Random Forest engine.
   - Clickable zero-typing quick-prompt chips (e.g. *Test Heatwave*, *Test Monsoon*, *Explain ISI/FFMC*, *E-Waste Sensor Protocols*).
   - Tactical threat output badges and operational incident checklists.

4. **📊 Model Analytics & Core Metrics:**
   - Multi-algorithm benchmark comparison (Random Forest, Gradient Boosting, Logistic Regression).
   - **Holdout Test Metrics:** Accuracy: `1.000` | Precision: `1.000` | Recall: `1.000` | F1: `1.000` | ROC-AUC: `1.000`.
   - **5-Fold Stratified Cross-Validation:** F1-score `0.982 ± 0.012` (`[0.963, 0.982, 0.982, 1.000, 0.981]`).
   - Feature Importance Ranking: **ISI (33.8%)** and **FFMC (28.4%)** drive over 62% of fire spread decisions.

5. **♻️ BCS508 Eco-Tech & E-Waste Terminal:**
   - Analysis of wildfire carbon surge ($CO_2$, $CO$, $PM_{2.5}$) and ecological biotope damage.
   - Green IoT hardware guidelines: LoRaWAN telemetry, ambient solar harvesters, non-toxic $LiFePO_4$ batteries, modular socketed PCBs, and certified EPR e-waste take-back recycling.

---

## 🚦 Multi-Tier Early Warning Protocol

- 🟢 **DEFCON 4 // LOW RISK ($P < 0.35$):** Normal conditions. Moisture resilient. Standard automated watchtower optical scanning active.
- 🟡 **DEFCON 2 // MODERATE RISK ($0.35 \le P < 0.70$):** Elevated thermal hazard. Enforce ban on agricultural burning; dispatch drone patrols along forest corridors.
- 🔴 **DEFCON 1 // CRITICAL EVENT ($P \ge 0.70$):** Extreme wildfire threat! Flash alerts to civil protection, standby aerial water-bombing, and containment fireline preparation.
