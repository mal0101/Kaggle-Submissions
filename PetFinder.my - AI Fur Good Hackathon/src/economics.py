"""Phase 2 unit economics — recomputable, assumption-explicit.

Rubric unit: monthly hosting + inference cost PER 1,000 ACTIVE USERS vs
expected funds raised per 1,000 users (brain/02). Every monetary input is
an explicit ASSUMPTION parameter (verify dated prices before submission);
the near-zero design properties (static hosting, precomputed predictions,
client-side scoring) are what make the default cost inputs $0 — that is a
design claim to demonstrate in Phase 4, not a vendor price claim.

Wait-day midpoints by AdoptionSpeed class are ASSUMPTIONS following the
original Adoption Prediction competition's class meanings (0=same day ..
4=none within 100 days). The bundled data has no data dictionary, so the
entrant must verify against the original competition page before quoting.
"""
from __future__ import annotations

from dataclasses import dataclass

# Assumed representative days per AdoptionSpeed class (verify! see docstring).
WAIT_DAYS = {0: 0.5, 1: 4.0, 2: 19.0, 3: 60.0, 4: 120.0}


@dataclass
class Assumptions:
    users_per_unit: int = 1_000
    hosting_usd_per_month: float = 0.0  # static free-tier design assumption (verify limits)
    inference_usd_per_1000_fresh_scores: float = 0.0  # client-side scoring design assumption
    server_fallback_share: float = 0.0  # share of scores needing a server (0 = fully client-side demo)
    server_usd_per_1000_scores: float = 2.0  # ILLUSTRATIVE serverless scenario input (verify)
    payment_fee_pct: float = 2.9  # ILLUSTRATIVE card fee % (verify MY-market pricing)
    payment_fee_fixed_usd: float = 0.30  # ILLUSTRATIVE per-transaction fixed fee (verify)
    care_cost_usd_per_day: float = 0.50  # ASSUMPTION within 0.25-1.00 sensitivity band
    bot_share_filtered: float = 0.05  # ASSUMPTION: invalid engagement filtered by safeguards


def funding_goal_usd(predicted_class: int, a: Assumptions = Assumptions()) -> float:
    """Sponsor goal for one pet = assumed wait days x assumed daily care cost."""
    return round(WAIT_DAYS[int(predicted_class)] * a.care_cost_usd_per_day, 2)


def monthly_cost_usd(a: Assumptions = Assumptions()) -> float:
    """Hosting + inference cost per 1,000 users under the design assumptions."""
    inference = a.inference_usd_per_1000_fresh_scores + (
        a.server_fallback_share * a.server_usd_per_1000_scores
    )
    return round(a.hosting_usd_per_month + inference, 2)


def monthly_funds_usd(conversion: float, avg_gift_usd: float, a: Assumptions = Assumptions()) -> dict:
    """Gross/net funds per 1,000 users for one conversion x gift scenario."""
    engaged = a.users_per_unit * (1 - a.bot_share_filtered)
    gifts = engaged * conversion
    gross = gifts * avg_gift_usd
    fees = gifts * (avg_gift_usd * a.payment_fee_pct / 100 + a.payment_fee_fixed_usd)
    return {"gifts": round(gifts, 2), "gross_usd": round(gross, 2), "net_usd": round(gross - fees, 2)}


def sensitivity_table(a: Assumptions = Assumptions()) -> list[dict]:
    rows = []
    for gift in (3.0, 5.0, 10.0, 20.0):
        for conv in (0.005, 0.01, 0.03, 0.05, 0.10):
            funds = monthly_funds_usd(conv, gift, a)
            rows.append(
                {
                    "avg_gift_usd": gift,
                    "conversion": conv,
                    "gifts_per_1000_users": funds["gifts"],
                    "gross_usd": funds["gross_usd"],
                    "net_usd": funds["net_usd"],
                }
            )
    return rows
