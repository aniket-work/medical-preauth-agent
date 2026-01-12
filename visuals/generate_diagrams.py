import base64
import requests
import os

# Ensure images directory exists
os.makedirs("images", exist_ok=True)

diagrams = {
    "architecture-diagram": """
    graph TD
        subgraph Agentic_Layer
            PA[Policy Analyst]
            CR[Clinical Reviewer]
            DE[Decision Engine]
        end
        
        subgraph Data_Layer
            P_Data[Patient Notes]
            Pol_Data[Insurance Policy]
        end
        
        Orchestrator[Main Orchestrator]
        Output[Approval Report]
        
        P_Data --> Orchestrator
        Pol_Data --> Orchestrator
        
        Orchestrator --> PA
        Orchestrator --> CR
        
        PA -- Extracted Criteria --> DE
        CR -- Clinical Findings --> DE
        
        DE -- Final Decision --> Output
        
        style Orchestrator fill:#f9f,stroke:#333,stroke-width:2px
        style DE fill:#dfd,stroke:#333,stroke-width:4px
    """,
    
    "process-flow": """
    sequenceDiagram
        participant Main as Orchestrator
        participant PA as Policy Analyst
        participant CR as Clinical Reviewer
        participant DE as Decision Engine
        
        Main->>PA: Analyze Insurance Policy
        PA-->>Main: Return Approval Criteria
        
        Main->>CR: Review Patient Clinical Notes
        CR-->>Main: Return Clinical Findings
        
        Main->>DE: Evaluate Findings vs Criteria
        DE->>DE: Compute Confidence Score
        DE-->>Main: Return Final Decision (Approved/Denied)
    """,
    
    "class-structure": """
    classDiagram
        class PatientCase {
            +String patient_id
            +String diagnosis_code
            +String clinical_notes
        }
        
        class InsurancePolicy {
            +String policy_id
            +List[String] criteria
        }
        
        class PolicyAnalyst {
            +analyze_policy(policy)
        }
        
        class ClinicalReviewer {
            +review_case(case)
        }
        
        class DecisionEngine {
            +make_decision(findings, criteria)
        }
        
        PolicyAnalyst ..> InsurancePolicy
        ClinicalReviewer ..> PatientCase
    """
}

def generate_diagrams():
    print("Generating Mermaid Diagrams...")
    for name, code in diagrams.items():
        try:
            print(f"  - Generating {name}.png...")
            graphbytes = code.encode("utf8")
            base64_bytes = base64.b64encode(graphbytes)
            base64_string = base64_bytes.decode("ascii")
            url = f"https://mermaid.ink/img/{base64_string}"
            
            response = requests.get(url)
            if response.status_code == 200:
                with open(f"images/{name}.png", 'wb') as f:
                    f.write(response.content)
                print(f"    SUCCESS: Saved to images/{name}.png")
            else:
                print(f"    ERROR: Failed to download {name} (Status: {response.status_code})")
        except Exception as e:
            print(f"    EXCEPTION: {str(e)}")

if __name__ == "__main__":
    generate_diagrams()
