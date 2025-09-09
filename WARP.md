# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Commands

- Install deps:
  - Windows (PowerShell): python -m pip install -r requirements.txt
- Run the Streamlit app (primary workflow):
  - streamlit run app/app.py
- One-command demo launcher (installs deps, seeds sample data, starts app):
  - python run_demo.py
- Lint (ruff optional; if not installed, skip):
  - ruff check .
- Format (black optional; if not installed, skip):
  - black .
- Run a specific Streamlit page section (dev tip): use --server.runOnSave=true to live-reload changes
  - streamlit run app/app.py --server.runOnSave=true
- TensorFlow note: The project imports tensorflow in models/health_classifier.py, but the app path uses rule-based inference by default. GPU isn’t required.

## Test and quick sanity checks

- No formal test suite exists. To sanity-check core modules from the CLI:
  - Python REPL NDVI check:
    - python - <<'PY'
      from utils.spectral_analysis import SpectralAnalyzer
      a = SpectralAnalyzer()
      # Replace with a local sample image path
      res = a.analyze_crop_health('data/sample_images/example.jpg') if False else None
      print('OK' if a is not None else 'ERR')
      PY
  - Generate sensor data without Streamlit:
    - python - <<'PY'
      from utils.sensor_data import SensorDataGenerator
      g = SensorDataGenerator()
      df = g.generate_realistic_data(days=1)
      print(df.head().to_string())
      PY

## High-level architecture

- UI layer: app/app.py
  - Streamlit dashboard. Orchestrates image upload, calls into analysis and sensor subsystems, renders metrics, maps, anomalies, and alerts. Uses session_state to persist generated sensor data.
- Analysis engine: utils/spectral_analysis.py (SpectralAnalyzer)
  - Loads RGB (and approximated multispectral) imagery.
  - Computes vegetation indices: NDVI, SAVI, GNDVI, EVI (RGB-approximated when NIR is absent).
  - Produces aggregate stats and a categorical health classification + recommendation.
  - Provides visualization helpers: create_health_map and detect_anomalies.
- Sensor subsystem: utils/sensor_data.py (SensorDataGenerator)
  - Synthesizes realistic time-series for 9 environmental parameters with diurnal/seasonal patterns.
  - Derives stress indicators (water/heat/pest/disease) and an overall stress score.
  - Exposes helpers: generate_alert_conditions (inject demo scenarios), get_current_conditions, generate_alerts.
- Alerting (extended, not wired in UI): utils/alert_system.py (AlertSystem)
  - Threshold- and rule-based alerts for moisture, temperature, humidity, NDVI, anomalies, and trends.
  - Maintains alert history; supports acknowledge/resolve. Can complement or replace sensor_gen.generate_alerts in the UI.
- Model layer: models/health_classifier.py (CropHealthClassifier)
  - Two paths: simple CNN or MobileNetV2 transfer learning. Not required for running the MVP.
  - Fallback rule_based_classification used by the app by default (HSV green/brightness heuristics).
- Entry script: run_demo.py
  - Performs environment checks, installs deps, creates folders, seeds sample sensor CSV, launches Streamlit.

## Repository conventions and notes

- Data dirs: data/sample_images and data/sensor_data are used during demos. run_demo.py creates data/temp and models/trained if missing.
- The Streamlit app saves uploaded images temporarily to data/temp_uploaded_image.png.
- README.md contains the user-facing Quick Start and Tech Overview. Follow it for onboarding; this file focuses on command hints and architecture.

## Common development flows in Warp

- Start the app with auto-reload while editing utils/* or models/*:
  - streamlit run app/app.py --server.runOnSave=true
- Iterate on spectral algorithms:
  - Edit utils/spectral_analysis.py, then trigger a re-run in the Streamlit UI or use the REPL sanity check above.
- Experiment with alerts:
  - Swap in AlertSystem inside app/app.py if you want richer alert objects; it’s currently not imported by default.
- Training experiments (optional):
  - From a Python REPL or script:
    - from models.health_classifier import CropHealthClassifier
    - clf = CropHealthClassifier(); clf.create_transfer_learning_model(); X,y = clf.generate_synthetic_data(); clf.train_model(X,y,epochs=1)
  - Save/load model: clf.save_model('models/trained/model.h5'); clf.load_model('models/trained/model.h5')


