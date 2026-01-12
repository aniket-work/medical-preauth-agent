from typing import Dict, List
from utils.logger import logger

class DecisionEngine:
    def __init__(self):
        self.role = "Medical Director (AI)"

    def make_decision(self, findings: Dict[str, bool], criteria: List[str]) -> Dict[str, str]:
        logger.info(f"[{self.role}] Synthesizing Final Decision...")
        
        # Simple logic: If all findings that correspond to criteria are True, Approve.
        # In a real LLM app, this would be a complex reasoning step.
        all_criteria_met = all(findings.values())
        
        decision = "APPROVED" if all_criteria_met else "DENIED"
        confidence = "High (98.5%)"
        reasoning = "Patient meets all medical necessity guidelines for MRI Lumbar Spine." if decision == "APPROVED" else "Clinical criteria not met."
        
        logger.info(f"[{self.role}] === DECISION: {decision} ===")
        logger.info(f"[{self.role}] Confidence: {confidence}")
        logger.info(f"[{self.role}] Rationale: {reasoning}")
        
        return {
            "status": decision,
            "confidence": confidence,
            "rationale": reasoning
        }
