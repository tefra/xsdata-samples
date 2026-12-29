from __future__ import annotations

from dataclasses import dataclass, field

from .local_service_ref_structure import LocalServiceRefStructure
from .name_of_class_communication_service_ref_structure_type import (
    NameOfClassCommunicationServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CommunicationServiceRefStructure(LocalServiceRefStructure):
    """
    Type for a reference to an COMMUNICATION SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CommunicationServiceRefStructure
    """

    name_of_ref_class: NameOfClassCommunicationServiceRefStructureType = field(
        default=NameOfClassCommunicationServiceRefStructureType.COMMUNICATION_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
