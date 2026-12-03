"""Monthly AWS cost by tag. Requires: pip install boto3 ; AWS creds with ce:GetCostAndUsage."""
import datetime as dt

import boto3


def main(tag_key: str = "cost-center") -> None:
    ce = boto3.client("ce")
    end = dt.date.today().replace(day=1)
    start = (end - dt.timedelta(days=1)).replace(day=1)
    resp = ce.get_cost_and_usage(
        TimePeriod={"Start": start.isoformat(), "End": end.isoformat()},
        Granularity="MONTHLY",
        Metrics=["UnblendedCost"],
        GroupBy=[{"Type": "TAG", "Key": tag_key}],
    )
    rows = resp["ResultsByTime"][0]["Groups"]
    for g in sorted(rows, key=lambda g: -float(g["Metrics"]["UnblendedCost"]["Amount"])):
        label = g["Keys"][0] or "UNTAGGED"
        print(f"{label:40s} ${float(g['Metrics']['UnblendedCost']['Amount']):>12,.2f}")


if __name__ == "__main__":
    main()
