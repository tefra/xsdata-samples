from __future__ import annotations

from dataclasses import dataclass, field

from .usage_validity_period_version_structure import (
    UsageValidityPeriodVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UsageValidityPeriod(UsageValidityPeriodVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
