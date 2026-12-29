from __future__ import annotations

from dataclasses import dataclass

from .locatable_spot_version_structure import LocatableSpotVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LocatableSpot(LocatableSpotVersionStructure):
    """
    An identifiable individual area within a given PASSENGER SPACE, which
    may potentially be allocated to a single passenger. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
