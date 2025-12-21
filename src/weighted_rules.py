import pandas as pd
import numpy as np

class WeightedRulePostProcessor:
    def __init__(self, rules_df, transaction_df):
        """
        rules_df: DataFrame chứa luật kết hợp (từ FP-Growth)
        transaction_df: DataFrame hóa đơn (InvoiceNo, Description, Quantity, UnitPrice)
        """
        self.rules = rules_df.copy()
        self.tx = transaction_df.copy()
        self.tx["Revenue"] = self.tx["Quantity"] * self.tx["UnitPrice"]

    def _parse_itemset(self, itemset_str):
        """
        Chuyển 'frozenset({...})' → list sản phẩm
        """
        return (
            itemset_str
            .replace("frozenset", "")
            .replace("{", "")
            .replace("}", "")
            .replace("'", "")
            .split(", ")
        )

    def compute_weighted_support(self):
        """
        Weighted support = doanh thu của các giao dịch chứa luật / tổng doanh thu
        """
        total_revenue = self.tx["Revenue"].sum()
        weighted_supports = []

        for _, row in self.rules.iterrows():
            items = (
                self._parse_itemset(row["antecedents"])
                + self._parse_itemset(row["consequents"])
            )

            invoice_revenue = (
                self.tx[self.tx["Description"].isin(items)]
                .groupby("InvoiceNo")["Revenue"]
                .sum()
            )

            weighted_supports.append(invoice_revenue.sum() / total_revenue)

        self.rules["weighted_support"] = weighted_supports
        return self.rules

    def compute_weighted_confidence(self):
        """
        Weighted confidence = weighted_support(X ∪ Y) / weighted_support(X)
        """
        weighted_conf = []

        for _, row in self.rules.iterrows():
            antecedents = self._parse_itemset(row["antecedents"])

            rev_xy = row["weighted_support"]

            rev_x = (
                self.tx[self.tx["Description"].isin(antecedents)]
                .groupby("InvoiceNo")["Revenue"]
                .sum()
                .sum()
            )

            weighted_conf.append(rev_xy / rev_x if rev_x > 0 else 0)

        self.rules["weighted_confidence"] = weighted_conf
        return self.rules

    def compute_weighted_lift(self):
        """
        Weighted lift = weighted_confidence / weighted_support(consequent)
        """
        weighted_lifts = []

        for _, row in self.rules.iterrows():
            consequents = self._parse_itemset(row["consequents"])

            rev_y = (
                self.tx[self.tx["Description"].isin(consequents)]
                .groupby("InvoiceNo")["Revenue"]
                .sum()
                .sum()
            )

            weighted_lifts.append(
                row["weighted_confidence"] / rev_y if rev_y > 0 else 0
            )

        self.rules["weighted_lift"] = weighted_lifts
        return self.rules
