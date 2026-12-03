# FinOps Practices
- Enforce tags (cost-center, owner, environment) in IaC — see `../terraform/tagged-bucket`.
- Monthly cost report by tag (`aws_cost_report.py`); chase UNTAGGED spend.
- Rightsize, schedule non-prod shutdowns, review commitments quarterly.
