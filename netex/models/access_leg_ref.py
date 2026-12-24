from __future__ import annotations

from dataclasses import dataclass

from .access_leg_ref_structure import AccessLegRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessLegRef(AccessLegRefStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"
