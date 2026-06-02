import unittest

from src.refund_engine import process_returns


class TestRefundEngine(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.refund_df, cls.summary = process_returns(
            "data/orders_final.csv",
            "data/returns_final.csv"
        )

    def test_invalid_order_rejected(self):

        invalid = self.refund_df[
            self.refund_df["order_id"] == "O010"
        ]

        self.assertEqual(
            invalid.iloc[0]["status"],
            "REJECTED"
        )

    def test_invalid_date_rejected(self):

        invalid = self.refund_df[
            self.refund_df["return_id"] == "R005"
        ]

        self.assertEqual(
            invalid.iloc[0]["status"],
            "REJECTED"
        )

    def test_full_refund_within_window(self):

        approved = self.refund_df[
            self.refund_df["status"] == "APPROVED"
        ]

        self.assertTrue(
            (approved["refund_amount"] > 0).all()
        )

    def test_late_return_no_refund(self):

        late = self.refund_df[
            self.refund_df["status"] == "LATE"
        ]

        if len(late) > 0:
            self.assertTrue(
                (late["refund_amount"] == 0).all()
            )

    def test_damaged_full_refund(self):

        damaged = self.refund_df[
            self.refund_df["reason"] == "DAMAGED"
        ]

        for _, row in damaged.iterrows():

            self.assertEqual(
                row["refund_amount"],
                row["order_amount"]
            )

    def test_refund_calculation(self):

        approved = self.refund_df[
            self.refund_df["status"] == "APPROVED"
        ]

        for _, row in approved.iterrows():

            self.assertEqual(
                row["refund_amount"],
                row["order_amount"]
            )


if __name__ == "__main__":
    unittest.main()