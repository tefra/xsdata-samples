from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ptab_alignment import StPtabAlignment
from ooxml.models.st_ptab_leader import StPtabLeader
from ooxml.models.st_ptab_relative_to import StPtabRelativeTo

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPtab:
    class Meta:
        name = "CT_PTab"

    alignment: StPtabAlignment = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    relative_to: StPtabRelativeTo = field(
        metadata={
            "name": "relativeTo",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    leader: StPtabLeader = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
