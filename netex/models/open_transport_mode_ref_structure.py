from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_open_transport_mode_ref_structure_type import (
    NameOfClassOpenTransportModeRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OpenTransportModeRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a TRANSPORT MODE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OpenTransportModeRefStructure
    """

    name_of_ref_class: NameOfClassOpenTransportModeRefStructureType = field(
        default=NameOfClassOpenTransportModeRefStructureType.OPEN_TRANSPORT_MODE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
