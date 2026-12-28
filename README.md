# SLOPEWATCH
### Landslide Monitoring & Early Warning Dashboard

SLOPEWATCH is a Python-based landslide monitoring and risk-assessment dashboard designed to bring together environmental monitoring, terrain visualisation, analytical insights, and geotechnical modelling in one interface.

The project explores how digital monitoring and visualisation tools can support the understanding of landslide-prone regions and changing slope conditions.

## Key Features

The dashboard currently includes seven sections:

- **Overview** – Central dashboard providing a summary of monitoring conditions.
- **Monitoring Stations** – Displays monitoring station information and sensor parameters.
- **Analytics** – Visual representation and analysis of monitoring data.
- **Alert Centre** – Interface for viewing risk-related alerts.
- **3D Terrain** – Three-dimensional terrain visualisation.
- **Simulation Lab** – Environment for exploring simulated landslide-related events.
- **Geotechnical Model** – Simplified geotechnical calculations for understanding slope stability.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard interface |
| Pandas | Data handling |
| NumPy | Numerical computations |
| Plotly | Interactive visualisations |

## Project Structure

```text
SLOPEWATCH/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

The repository currently publishes the main dashboard. Additional project modules and simulations are being retained separately for future integration.

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/anugyapachori/SLOPEWATCH.git
```

### 2. Navigate to the project directory

```bash
cd SLOPEWATCH
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch the dashboard

```bash
streamlit run app.py
```

The application will open in your browser at the local Streamlit address.

## Project Status

**Current stage:** Main dashboard published on GitHub.

The project is being developed incrementally. Additional monitoring, simulation, and visualisation components are planned for future integration.

## Important Note

SLOPEWATCH is a developing project and its current dashboard is intended for demonstration and exploration. It should not be treated as a certified landslide prediction or public-warning system.

## Repository

[GitHub – SLOPEWATCH](https://github.com/anugyapachori/SLOPEWATCH)
