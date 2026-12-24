from __future__ import annotations

from dataclasses import dataclass

from .spot_allocation_method_ref_structure import (
    SpotAllocationMethodRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotAllocationMethodRef(SpotAllocationMethodRefStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"
