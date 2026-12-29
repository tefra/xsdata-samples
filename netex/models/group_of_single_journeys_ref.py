from __future__ import annotations

from dataclasses import dataclass

from .group_of_single_journeys_ref_structure import (
    GroupOfSingleJourneysRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfSingleJourneysRef(GroupOfSingleJourneysRefStructure):
    """
    Reference to a GROUP OF SINGLE JOURNEYs. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
