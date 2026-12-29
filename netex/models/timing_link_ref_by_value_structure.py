from __future__ import annotations

from dataclasses import dataclass, field

from .link_ref_by_value_structure import LinkRefByValueStructure
from .name_of_class import NameOfClass

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimingLinkRefByValueStructure(LinkRefByValueStructure):
    """
    Type for a reference to a TIMING LINK LINK BY VALUE.

    Attributes:
        name_of_point_ref_class: Class of POINT referenced by LINK.
    """

    name_of_point_ref_class: NameOfClass = field(
        init=False,
        default=NameOfClass.TIMING_POINT,
        metadata={
            "name": "nameOfPointRefClass",
            "type": "Attribute",
        },
    )
