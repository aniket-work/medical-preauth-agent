from typing import List
from utils.logger import logger
from utils.mock_data import InsurancePolicy

class PolicyAnalyst:
    def __init__(self):
        self.role = "Policy Analyst"

    def analyze_policy(self, policy: InsurancePolicy) -> List[str]:
        logger.info(f"[{self.role}] Reading Policy: {policy.policy_name} ({policy.policy_id})...")
        # Simulating extraction of key criteria
        criteria = policy.criteria
        logger.info(f"[{self.role}] Extracted {len(criteria)} Approval Criteria.")
        for i, criterion in enumerate(criteria, 1):
             logger.info(f"  {i}. {criterion}")
        return criteria
