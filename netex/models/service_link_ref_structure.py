from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_service_link_ref_structure_type import (
    NameOfClassServiceLinkRefStructureType,
)
from .timing_link_ref_structure import TimingLinkRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceLinkRefStructure(TimingLinkRefStructure):
    """
    Type for a reference to a SERVICE LINK.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServiceLinkRefStructure
    """

    name_of_ref_class: NameOfClassServiceLinkRefStructureType = field(
        default=NameOfClassServiceLinkRefStructureType.SERVICE_LINK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
