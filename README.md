# Autonomous Medical Pre-Authorization Agent 🏥

![Title Animation](images/title-animation.gif)

A production-grade AI agent system designed to automate the complex process of medical prior authorization. This project demonstrates a multi-agent architecture that parses insurance policies, reviews clinical notes, and renders evidence-based decisions with high accuracy.

## 🚀 Key Features

- **Policy Analyst Agent**: Ingests and interprets complex insurance policy documents (Mock data).
- **Clinical Reviewer Agent**: Analyzes patient medical records to extract key clinical findings.
- **Decision Engine**: Synthesizes data to provide an "Approved" or "Denied" decision with a confidence score and rationale.
- **Explainable AI**: Provides a clear audit trail of *why* a decision was made.

## 🏗️ Architecture

![Architecture](images/architecture-diagram.png)

## 🛠️ Tech Stack

- **Python 3.12**
- **Rich**: For beautiful terminal interfaces and logging.
- **Mermaid.js**: For system architecture diagrams.
- **Mock Data Generation**: Simulating realistic healthcare scenarios.

## 📂 Project Structure

```bash
medical_preauth_agent/
├── agents/             # Agent logic (Policy, Clinical, Decision)
├── utils/              # Mock data and logging utilities
├── visuals/            # Scripts to generate diagrams and GIFs
├── images/             # Generated visual assets
└── main.py             # Entry point
```

## 🏃‍♂️ How to Run

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/aniket-work/medical-preauth-agent.git
    cd medical-preauth-agent
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Agent**:
    ```bash
    python main.py
    ```

## 📊 Process Flow

![Process Flow](images/process-flow.png)

## ⚠️ Disclaimer

This project is a Proof of Concept (PoC) designed for educational and experimental purposes. It is **not** a certified medical device and should not be used for actual patient care or insurance processing without rigorous validation and regulatory compliance.

## 👨‍💻 Author

Built by Aniket as an experiment in autonomous AI agents for healthcare.
