# AI Weapon Target Assignment (WTA) Decision Support System

**Summer Internship Project — DRDO, Solid State Physics Laboratory (SSPL)**

An AI-powered decision-support system that assists a commander in assigning the
right weapon to the right target under battlefield conditions. The system
combines a learned Graph Attention Network for weapon-target compatibility
scoring, a rule-based tactical optimizer, SHAP-based explainability, a
FastAPI decision-serving backend, and a real-time Streamlit command dashboard.

---

## 1. Architecture Overview

```
                    Battlefield Simulator
                    (scenarios, targets, weapons, threats)
                               |
                               v
                    Graph Builder
                    (weapon-target graph construction)
                               |
                               v
                    Graph Attention Network (GAT)
                    compatibility model
                               |
                               v
                    WTA Optimizer
                    - best single pick
                    - multi-plan (top-N) ranked strategy
                               |
                               v
                    SHAP Explainability
                    (why this weapon)
                               |
              -----------------------------------
              |                                   |
              v                                   v
       FastAPI Backend                   Streamlit
       (/assign endpoint)  <--- HTTP ---  Commander Dashboard
```

The dashboard calls the FastAPI backend for weapon-target assignment plans;
if the API is unreachable, it falls back to calling the optimizer directly
in-process so the demo never breaks mid-presentation.

---

## 2. AI Pipeline

**Input:** for a given weapon-target pair, a small graph is built with:

- **Node features (5 per node):** normalized range/priority, kill
  probability/distance, quantity/speed, cost (weapon side), threat score
- **Edge features (7):** range-distance gap, kill probability, priority,
  distance, speed, threat score, quantity

**Model:** a 2-layer Graph Attention Network (`GATConv`, 4 attention heads
in the first layer) followed by an edge classifier (`Linear -> ReLU ->
Linear`) that outputs a compatibility probability for the weapon-target
edge. Trained on a generated dataset of ~5,000 synthetic weapon-target
graphs (`data/wta_dataset.csv`, `graph/graph_dataset.py`) using
cross-entropy loss and the Adam optimizer. Trained weights are stored at
`models/gat_model.pth`.

**Optimizer (`optimizer/wta_optimizer.py`):** combines the GAT
compatibility score with threat priority, kill probability, and inventory
availability into a single ranking score. Two modes:
- `select_best_weapon()` - single best pick per target
- `generate_plans()` - top-N ranked candidate weapons per target (the
  "multi-plan strategy layer"), so a commander sees alternatives, not
  just one forced choice

**Explainability (`ai_model/shap_explainer.py`,
`services/explanation_service.py`):** real SHAP values (`KernelExplainer`)
computed over the edge feature vector, combined with rule-based reasons
(range check, inventory, threat level) into a human-readable explanation.
For performance, SHAP is only computed for the top-ranked candidate per
target, not every candidate weapon evaluated.

---

## 3. Folder Structure

```
AI_WTA_DRDO/
  ai_model/            AI_model, training, inference, SHAP explainer
  api/                 FastAPI backend (decision-serving endpoint)
  dashboard/           Streamlit commander dashboard
    components/        Individual UI panels (cards, tables, charts)
    services/           Dashboard-side API client
    utils/               Central theme/color constants
    assets/              Custom CSS
  data/                 Training dataset + generator
  graph/                Weapon-target graph construction
  models/               Trained model weights (gat_model.pth)
  optimizer/            WTA scoring + multi-plan strategy logic
  reports/               Generated PDF mission reports (created at runtime)
  services/               AI assignment, explanation, report, CSV export services
  simulator/              Battlefield, weapons, targets, threat assessment, scenarios
  tests/                 Automated pytest test suite
  main.py                 Standalone CLI demo (no dashboard/API needed)
  requirements.txt
  README.md
```

---

## 4. How to Run

**1. Install dependencies:**
```powershell
pip install -r requirements.txt
```

**2. Start the FastAPI backend** (in its own terminal):
```powershell
python -m uvicorn api.main:app --reload --port 8000
```

**3. Start the Streamlit dashboard** (in a second terminal):
```powershell
python -m streamlit run dashboard/app.py
```

**4. (Optional) Run the standalone CLI demo** - exercises the simulator
and battlefield assignment logic without needing the dashboard or API:
```powershell
python main.py
```

**5. Run the test suite:**
```powershell
python -m pytest tests/ -v
```

If any of the above commands aren't recognized by your terminal directly
(e.g. `streamlit: command not found`), prefix with `python -m` as shown -
this runs the tool through Python's module system regardless of PATH
configuration.

---

## 5. Dashboard Features

- Real-time tactical battlefield visualization (radar rings, weapon range
  circles, live/destroyed target markers, AI assignment lines)
- 5 battlefield scenarios: Random, Drone Swarm, Missile Attack, Air Strike,
  Mixed Attack
- AI-recommended weapon assignments with confidence scores and SHAP-backed
  reasoning
- Multi-plan strategy view - top 3 ranked weapon alternatives per target
- Mission analytics (success rate, confidence, inventory usage, risk level)
- Weapon inventory and detailed target intelligence tables
- CSV export (targets, assignments) and PDF mission report generation

---

## 6. Known Limitations / Future Work

- SHAP explanation currently takes several seconds per target
  (`KernelExplainer` with model re-inference); acceptable for a
  demo/decision-support tool, not yet optimized for hard real-time use
- The FastAPI backend and the in-dashboard optimizer are functionally
  duplicated as a deliberate fallback design - a production version would
  route exclusively through the API
- No authentication/access control on the FastAPI endpoint (not required
  for a research prototype, would be needed for deployment)
- Battlefield simulation is 2D and does not model terrain, weather, or
  multi-target simultaneous engagements
- Threat classification uses a fixed weighted formula
  (`simulator/threat_assessment.py`); a learned threat model could replace
  this in future work

---

## 7. Test Coverage

`tests/` contains automated `pytest` unit tests covering:
- Weapon firing/inventory logic and Target state initialization
- Threat assessment scoring (priority, distance, speed, target-type
  weighting)
- WTA Optimizer scoring, range/inventory filtering, and multi-plan ranking
  (using mocked AI/explainer dependencies so tests run fast and don't
  require the trained model)

`ai_model/manual_check_*.py`, `graph/manual_check_*.py`, and
`simulator/manual_check_*.py` are informal print-based sanity-check
scripts (not part of the automated suite) kept for quick manual
verification of the AI/graph pipeline during development.
