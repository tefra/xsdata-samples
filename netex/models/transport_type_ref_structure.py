from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_transport_type_ref_structure_type import (
    NameOfClassTransportTypeRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransportTypeRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassTransportTypeRefStructureType = field(
        default=NameOfClassTransportTypeRefStructureType.TRANSPORT_TYPE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
