import time
from rich.panel import Panel
from rich.table import Table
from utils.logger import logger, console
from utils.mock_data import MockDataGenerator
from agents.policy_analyst import PolicyAnalyst
from agents.clinical_reviewer import ClinicalReviewer
from agents.decision_engine import DecisionEngine

def main():
    console.clear()
    console.print(Panel.fit("[bold white]Autonomous Medical Pre-Authorization Agent[/]", style="bold blue"))
    
    # 1. Initialize Agents
    policy_agent = PolicyAnalyst()
    clinical_agent = ClinicalReviewer()
    decision_agent = DecisionEngine()
    
    # 2. Get Data
    case = MockDataGenerator.get_patient_case()
    policy = MockDataGenerator.get_insurance_policy()
    
    time.sleep(1) # Dramatic pause for GIF
    
    # 3. Policy Analysis
    criteria = policy_agent.analyze_policy(policy)
    time.sleep(1.5)
    
    # 4. Clinical Review
    findings = clinical_agent.review_case(case)
    time.sleep(1.5)
    
    # 5. Decision Making
    result = decision_agent.make_decision(findings, criteria)
    time.sleep(1)
    
    # 6. Final Output Table (Mandatory for GIF)
    table = Table(title="Pre-Authorization Request Report", show_header=True, header_style="bold magenta")
    table.add_column("Metric", style="dim")
    table.add_column("Value", style="bold")
    
    table.add_row("Patient ID", case.patient_id)
    table.add_row("Procedure", f"{case.procedure_code} (MRI)")
    table.add_row("Policy Ref", policy.policy_id)
    table.add_row("Status", f"[green]{result['status']}[/]")
    table.add_row("Confidence", result['confidence'])
    
    console.print()
    console.print(table)
    console.print(Panel(result['rationale'], title="Reasoning", style="green"))

if __name__ == "__main__":
    main()
