"""Loads src/seed_data.yml into the runtime objects generators.py works with.

Static, editor-friendly data (job titles, site info, subscription tiers, and
their relative weights) lives in seed_data.yml. This module is the only place
that turns that data into real Site/Subscription instances and weighted
pickers - everything else should import from here instead of touching the
YAML directly.
"""
import datetime
import random
from pathlib import Path
from uuid import uuid1

from .custom_dataclasses import Site, Subscription
from .utils import get_seeds

_SEED_FILE = Path(__file__).parent / "seed_data.yml"
_raw = get_seeds(_SEED_FILE)

COMPANY_FOUNDED: datetime.date = datetime.date.fromisoformat(_raw["company_founded"])

# Sites, keyed by site code (e.g. "TORONTO"). Ids and seats_used are runtime
# state, not seed data, so they're set here rather than read from the YAML.
SITES: dict[str, Site] = {
    code: Site(id=str(uuid1()), seats_used=0, **fields)
    for code, fields in _raw["sites"].items()
}

# Mutable pool of site codes still accepting new employees. generators.py
# pops from this as sites fill up, so it's a list (not e.g. SITES.keys())
# and must stay a plain module-level list rather than being recomputed.
SITE_MAPPER: list[str] = list(SITES.keys())

# subscriptions is a dict keyed by a short handle (e.g. "PremiumFamily") -
# only the values (name/current_price/description/weight) matter here.
SUBSCRIPTIONS: list[Subscription] = [
    Subscription(
        id=str(uuid1()),
        name=sub["name"],
        current_price=sub["current_price"],
        description=sub["description"],
    )
    for sub in _raw["subscriptions"].values()
]
SUBSCRIPTION_WEIGHTS: list[float] = [
    sub["weight"] for sub in _raw["subscriptions"].values()
]

# Lookup by subscription id, e.g. for pricing a transaction against a
# client's current_subscription.
SUB_MAPPER: dict[str, Subscription] = {sub.id: sub for sub in SUBSCRIPTIONS}

# jobs is a flat {job title: weight} mapping.
JOB_NAMES: list[str] = list(_raw["jobs"].keys())
JOB_WEIGHTS: list[float] = list(_raw["jobs"].values())


def random_job() -> str:
    """Pick a job title, weighted per seed_data.yml."""
    return random.choices(JOB_NAMES, weights=JOB_WEIGHTS, k=1)[0]


def random_subscription() -> Subscription:
    """Pick a subscription tier, weighted per seed_data.yml."""
    return random.choices(SUBSCRIPTIONS, weights=SUBSCRIPTION_WEIGHTS, k=1)[0]
