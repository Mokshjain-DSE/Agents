# 📘 Project overview

# 🏬 Warehouse AI System

A modular, intelligent inventory system built using:

- ✅ Python OOP
- 🧠 Machine Learning (Sklearn)
- 🤖 AI Agents (Rule-based + ML logic)
- 📦 Inventory Management
- 📊 Streamlit Dashboard
- 📁 SQLite + JSON + CSV Export
- 🧪 Future: Reinforcement Learning (RL)

---

## 🚀 Features

- Add/view/remove products
- Threshold alerting agent
- Smart ML-based demand predictor
- Agentic approval from Finance + Logistics
- Streamlit GUI interface
- Data export to JSON/CSV
- Budget tracking & restock logic

---

## 🔧 Install

```bash
git clone https://github.com/yourname/warehouse-ai-system.git
cd warehouse-ai-system
pip install -r requirements.txt




Layer			Responsibility

agents/			Holds all autonomous AI/ML logic agents (Finance, Restock, etc.)
models/			ML training & prediction models (like linear regression, demand forecasting)
core/			Core objects like Warehouse, Item, and business rules
streamlit_ui/		Streamlit dashboard frontend
data/			Store temporary/exported files (CSV, DB, JSON)
rl/			RL agents that learn reward-based restocking policy (future extension)
main.py			Simulation CLI entry point or backend orchestrator

