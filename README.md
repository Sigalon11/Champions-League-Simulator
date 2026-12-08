# 🏆 UEFA Champions League 2026/27 Simulator

A Python-based, object-oriented football tournament simulator replicating the official UEFA Champions League format (League Phase + Knockout Stages).

## ✨ Key Features
* **Authentic League Phase Draw:** Generates 8 fixtures per team (4 Home, 4 Away) across 4 seeding pots while enforcing UEFA draw constraints (no same-country matchups, max 2 opponents per pot).
* **Realistic Match Engine:** Simulates match scores using normal distribution probability models weighted by team ratings and home-field advantage.
* **Live Player Statistics:** Dynamically tracks individual goalscorers and assisters across all 36 clubs throughout the tournament.
* **Knockout Stage Progression:** Supports two-legged ties (aggregate scoring), extra time, penalty shootouts, and seeded bracket pairings.
* **Interactive Terminal UI:** Paced console output with stage headers and cross-platform input buffer handling.

## 📁 Project Structure
* `ChampionsLeague.py` — Core tournament flow, draw algorithms, match simulation, and standings logic.
* `models.py` — OOP data models (`Team` and `Players` classes).
* `teams_data.py` — Database of all 36 participating clubs, squad lineups, seeding pots, and ratings.
* `utils.py` — Terminal formatting (`header_printer`) and cross-platform `pause()` utility.

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/Sigalon11/Champions-League-Simulator.git](https://github.com/Sigalon11/Champions-League-Simulator.git)
   cd Champions-League-Simulator