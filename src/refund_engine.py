import pandas as pd
import json
import os
from datetime import datetime

RETURN_WINDOW = 7


def process_returns(order_file, return_file):

    orders_df = pd.read_csv(order_file)
    returns_df = pd.read_csv(return_file)

    valid_orders = set(orders_df["order_id"])

    refund_rows = []

    approved = 0
    rejected = 0
    late = 0
    total_refund = 0

    for _, ret in returns_df.iterrows():

        order_id = ret["order_id"]

        # Invalid order
        if order_id not in valid_orders:

            refund_rows.append({
                "return_id": ret["return_id"],
                "order_id": order_id,
                "status": "REJECTED",
                "refund_amount": 0
            })

            rejected += 1
            continue

        try:
            return_date = datetime.strptime(
                str(ret["return_date"]),
                "%Y-%m-%d"
            )

        except ValueError:

            refund_rows.append({
                "return_id": ret["return_id"],
                "order_id": order_id,
                "status": "REJECTED",
                "refund_amount": 0
            })

            rejected += 1
            continue

        order = orders_df[
            orders_df["order_id"] == order_id
        ].iloc[0]

        order_date = datetime.strptime(
            str(order["order_date"]),
            "%Y-%m-%d"
        )

        amount = float(order["order_amount"])

        reason = str(ret["reason"]).upper()

        days = (return_date - order_date).days

        # DAMAGED always full refund
        if reason == "DAMAGED":

            status = "APPROVED"
            refund = amount
            approved += 1

        elif days <= RETURN_WINDOW:

            status = "APPROVED"
            refund = amount
            approved += 1

        else:

            status = "LATE"
            refund = 0
            late += 1

        total_refund += refund

        refund_rows.append({

            "return_id": ret["return_id"],
            "order_id": order_id,
            "reason": reason,
            "order_amount": amount,
            "refund_amount": refund,
            "status": status

        })

    refund_df = pd.DataFrame(refund_rows)

    summary = {
        "approved_returns": approved,
        "rejected_returns": rejected,
        "late_returns": late,
        "total_refund_amount": total_refund
    }

    os.makedirs("outputs", exist_ok=True)

    refund_df.to_csv(
        "outputs/refund_report.csv",
        index=False
    )

    with open(
        "outputs/return_summary.json",
        "w"
    ) as f:

        json.dump(summary, f, indent=4)

    return refund_df, summary


if __name__ == "__main__":

    refund_df, summary = process_returns(
        "data/orders_final.csv",
        "data/returns_final.csv"
    )

    print(refund_df)
    print(summary)