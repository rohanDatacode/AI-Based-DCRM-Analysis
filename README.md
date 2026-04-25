<div align="center">

# AI-Based DCRM Analysis & Monitoring Platform
### 🏆 Winner - Smart India Hackathon 2025
**Problem Statement ID:** 25189 | **Organization:** Ministry of Power (MoP) | **Team:** AsyncRifters_09

![Status](https://img.shields.io/badge/Status-Production-success?style=for-the-badge)
![Tech](https://img.shields.io/badge/Stack-Next.js%20|%20FastAPI%20|%20GLM--4-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-orange?style=for-the-badge)

**"Revolutionizing Circuit Breaker Diagnostics with Generative AI"**

A comprehensive AI-driven diagnostic framework that performs detailed analysis of Dynamic Contact Resistance Measurement (DCRM) signatures from EHV circuit breakers, enabling early detection and classification of abnormalities at the component level.

</div>

---

## 📖 Table of Contents
1. [Problem Statement](#-problem-statement)
2. [Our Solution](#-our-solution)
3. [System Architecture](#-system-architecture)
4. [Key Features](#-key-features)
5. [Technology Stack](#-technology-stack)
6. [Project Structure](#-project-structure)
7. [Installation & Setup](#-installation--setup)

---

## 🚨 Problem Statement

**ID:** 25189  
**Theme:** Renewable / Sustainable Energy  
**Category:** Software  

**Background:**  
Extra High Voltage (EHV) circuit breakers are critical for power transmission safety. Diagnosing their health currently relies on **Dynamic Contact Resistance Measurement (DCRM)**. However, analyzing these resistance signatures is:
- **Manual & Time-Consuming:** Experts must visually inspect complex waveforms.
- **Subjective:** Interpretation varies between engineers.
- **Reactive:** Subtle abnormalities (early wear) are often missed until major failure occurs.

**The Challenge:**  
To build an automated, intelligent system that can analyze DCRM signatures with high precision, identifying specific component-level issues (Arcing Contacts, Main Contacts, Damping Mechanism) and predicting potential faults.

---

## 💡 Our Solution

We developed an **AI-Native DCRM Analysis Platform** that transforms raw CSV test data into actionable maintenance insights within seconds.

### How it Solves the Problem:
1.  **Automated Data Processing**: Instantly parses heterogeneous DCRM CSV files, normalizing data for analysis.
2.  **Hybrid AI Engine**:
    *   **Discriminative AI (XGBoost/AdaBoost)**: Classifies breaker health and detects anomalies with high precision.
    *   **Explainable AI (SHAP)**: Identifies *exactly which part* of the waveform caused the anomaly (e.g., "Resistance spike at 45ms").
    *   **Generative AI (GLM-4-Flash)**: Acts as a "Virtual Senior Engineer", reading the SHAP data and generating a natural language report explaining *why* the breaker is faulty and recommending specific maintenance actions.
3.  **Visual Analytics**: Overlays "Ideal/Reference" signatures against "Test" signatures to visualize deviations clearly.

---

## 🏗 System Architecture

The system follows a modern **Event-Driven Microservices** pattern, separating the high-performance frontend from the computation-heavy Python backend.

```mermaid
graph TD
    subgraph "Frontend Layer (Next.js)"
        UI[User Dashboard]
        Upload[CSV Upload Module]
        Viz[Recharts Waveform Visualization]
    end

    subgraph "Data Layer"
        Supabase[(PostgreSQL Database)]
        Storage[File Storage]
    end

    subgraph "Intelligent Backend (FastAPI)"
        Parser[CSV Parser & Normalizer]
        Feature[Feature Extraction]
        ML[XGBoost/AdaBoost Engine]
        SHAP[SHAP Explainer]
        GenAI[GLM-4 Generative Agent]
    end

    UI --> |Uploads CSV| Upload
    Upload --> |Stores File| Storage
    Upload --> |Triggers Analysis| Parser
    Parser --> Feature
    Feature --> ML
    ML --> |Predictions| SHAP
    SHAP --> |Explanation Data| GenAI
    GenAI --> |Abnormality Report| Supabase
    Supabase --> |Syncs Data| UI
    Viz --> |Fetches Data| Supabase
```

---

## 🚀 Key Features

### 1. 🔍 Advanced Comparative Analysis
- **3-Column View:** Compare **Ideal vs. Test** data side-by-side with a calculated **Difference** overlay.
- **Auto-Calculations:** Automatically computes Velocity (m/s), Travel (mm), and Resistance (μΩ) metrics.

### 2. 🤖 Generative AI Diagnostics
- Powered by **ZhipuAI GLM-4**.
- Translates complex numerical deviations into human-readable **Abnormality Reports**.
- Provides specific **Maintenance Schedules** (e.g., "Inspect Nozzle Contacts during next outage").

### 3. 📊 Component-Level Health Scoring
- **Arc Contacts:** Analyzes dynamic resistance phases for wear/erosion.
- **Main Contacts:** Checks static resistance for oxidation or looseness.
- **Operating Mechanism:** Evaluates travel curves for damping/friction issues.

### 4. 🌓 Adaptive UI
- Professional **Dark/Light Mode** support.
- **Glassmorphism Design** for a premium, modern dashboard experience.

---

## 🛠 Technology Stack

| Domain | Tech | Role |
| :--- | :--- | :--- |
| **Frontend** | **Next.js 14**, TypeScript | App Router, SSR/CSR, Responsive UI |
| **Styling** | **Tailwind CSS**, Shadcn UI | Component Library, Theming, Animations |
| **Backend** | **FastAPI** (Python 3.10+) | Async API, ML Inference, Data Processing |
| **Database** | **PostgreSQL** (Supabase) | Relational Data, Prisma ORM |
| **AI / ML** | **Scikit-learn**, XGBoost | Classification Models |
| **Explainability**| **SHAP** (Shapley Additive Explanations)| Model Interpretability |
| **GenAI** | **LangChain**, **GLM-4-Flash** | Report Generation, RAG |
| **Visualization**| **Recharts** | Interactive High-Performance Charts |

---

## 📂 Project Structure

```bash
AI-Based-DCRM-Analysis/
├── src/                        # Frontend (Next.js)
│   ├── app/                    # App Router Pages
│   ├── components/             # Reusable UI Components
│   │   ├── charts/             # Waveform & ML Visualizations
│   │   └── ui/                 # Shadcn Atoms
│   ├── lib/                    # Utilities (Prisma, DB)
│   └── scripts/                # Setup scripts
├── backend/                    # Backend (FastAPI)
│   ├── app/
│   │   ├── routers/            # API Endpoints (Auth, Diagnostics)
│   │   ├── services/           # Business Logic (ML, GenAI)
│   │   └── models.py           # Pydantic Schemas
│   ├── dcrm_models/            # Trained Model Patterns
│   └── requirements.txt        # Python Dependencies
├── prisma/                     # Database Schema
├── public/                     # Static Assets
└── README.md                   # Documentation
```

---

## 💿 Installation & Setup

### Prerequisites
- Node.js (v18+)
- Python (v3.10+)
- PostgreSQL Database (Supabase)

### 1. Backend Setup
```bash
cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

### 2. Frontend Setup
```bash
# In root directory
npm install
npm run dev
```

### 3. Environment Config
Create a `.env` file with:
```env
DATABASE_URL="postgresql://..."
ZAI_API_KEY="your-glm-4-key"
ZAI_BASE_URL="https://open.bigmodel.cn/api/paas/v4/"
```

---

<div align="center">

**Developed with ❤️ by Team AsyncRifters_09**
*Creating Smarter Grids for a Sustainable Future*

</div>
