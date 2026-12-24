from __future__ import annotations

from dataclasses import dataclass

from .alternative_mode_leg_ref_structure import AlternativeModeLegRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AlternativeModeLegRef(AlternativeModeLegRefStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"
