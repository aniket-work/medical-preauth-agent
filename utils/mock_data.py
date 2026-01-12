from dataclasses import dataclass
from typing import List, Dict
import random

@dataclass
class PatientCase:
    patient_id: str
    name: str
    age: int
    diagnosis_code: str
    procedure_code: str
    clinical_notes: str

@dataclass
class InsurancePolicy:
    policy_id: str
    policy_name: str
    procedure_code: str
    criteria: List[str]

class MockDataGenerator:
    @staticmethod
    def get_patient_case() -> PatientCase:
        # Simulating a complex case: MRI for Lower Back Pain
        return PatientCase(
            patient_id="PT-2024-8921",
            name="John Doe",
            age=45,
            diagnosis_code="M54.5", # Low back pain
            procedure_code="72148", # MRI Lumbar Spine
            clinical_notes="""
            Patient presents with chronic lower back pain for 8 weeks.
            History: No history of trauma or cancer.
            Physical Exam: Positive Straight Leg Raise test on right side.
            Conservative Therapy: Completed 6 weeks of physical therapy with no improvement.
            Medications: NSAIDs taken for 6 weeks with minimal relief.
            Red Flags: No weight loss, fever, or bladder dysfunction.
            Request: MRI of Lumbar Spine to rule out herniated disc.
            """
        )

    @staticmethod
    def get_insurance_policy() -> InsurancePolicy:
        return InsurancePolicy(
            policy_id="POL-LBP-2024",
            policy_name="Lumbar Spine MRI Coverage Policy",
            procedure_code="72148",
            criteria=[
                "Pain duration greater than 6 weeks",
                "Failure of at least 6 weeks of conservative therapy (PT + NSAIDs)",
                "Positive neurological findings (e.g., Straight Leg Raise)",
                "Absence of 'red flag' symptoms unless immediate imaging is indicated"
            ]
        )
