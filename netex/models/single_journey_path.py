from __future__ import annotations

from dataclasses import dataclass, field

from .single_journey_path_version_structure import (
    SingleJourneyPathVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SingleJourneyPath(SingleJourneyPathVersionStructure):
    """
    The planned movement of a public transport vehicle on a DAY TYPE from
    the start point to the end point of a JOURNEY PATTERN on a specified
    ROUTE. +v1.2.2.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
