from __future__ import annotations

from dataclasses import dataclass

from aixm.models.unplanned_holding_type import UnplannedHoldingType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class UnplannedHolding(UnplannedHoldingType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
