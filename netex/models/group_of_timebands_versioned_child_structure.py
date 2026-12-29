from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)
from .timeband_refs_rel_structure import TimebandRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfTimebandsVersionedChildStructure(GroupOfEntitiesVersionStructure):
    """
    Type for a GROUP OF TIMEBANDS.

    Attributes:
        timebands: The (inclusive) start time.
    """

    class Meta:
        name = "GroupOfTimebands_VersionedChildStructure"

    timebands: TimebandRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
