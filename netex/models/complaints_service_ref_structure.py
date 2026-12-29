from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_complaints_service_ref_structure_type import (
    NameOfClassComplaintsServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ComplaintsServiceRefStructure(LocalServiceRefStructure):
    """
    Type for a reference to an COMPLAINTS SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ComplaintsServiceRefStructure
    """

    name_of_ref_class: NameOfClassComplaintsServiceRefStructureType = field(
        default=NameOfClassComplaintsServiceRefStructureType.COMPLAINTS_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
