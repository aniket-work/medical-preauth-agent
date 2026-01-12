from typing import Dict
from utils.logger import logger
from utils.mock_data import PatientCase

class ClinicalReviewer:
    def __init__(self):
        self.role = "Clinical Reviewer"

    def review_case(self, case: PatientCase) -> Dict[str, bool]:
        logger.info(f"[{self.role}] Reviewing Clinical Notes for Patient: {case.patient_id}...")
        
        # Simulating LLM extraction logic (using detailed dictionary for demo)
        findings = {
            "pain_duration_met": "8 weeks" in case.clinical_notes,
            "conservative_therapy_met": "6 weeks of physical therapy" in case.clinical_notes,
            "neuro_findings_met": "Positive Straight Leg Raise" in case.clinical_notes,
            "red_flags_absent": "No weight loss, fever" in case.clinical_notes
        }
        
        logger.info(f"[{self.role}] Clinical Findings Extracted:")
        logger.info(f"  - Pain Duration > 6 weeks: {findings['pain_duration_met']}")
        logger.info(f"  - Conservative Therapy Complete: {findings['conservative_therapy_met']}")
        logger.info(f"  - Neurological Deficits: {findings['neuro_findings_met']}")
        
        return findings
