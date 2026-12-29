from __future__ import annotations

from dataclasses import dataclass

from .recharging_step_ref_structure import RechargingStepRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingStepRef(RechargingStepRefStructure):
    """
    Reference to a RECHARGING STEP. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
