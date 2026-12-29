from __future__ import annotations

from dataclasses import dataclass, field

from .fare_class_enumeration import FareClassEnumeration
from .type_of_value_version_structure import TypeOfValueVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ClassOfUseValueStructure(TypeOfValueVersionStructure):
    """
    Type for a TYPE OF CLASS OF USE.

    Attributes:
        fare_class: Fixed class associated with this CLASS OF USE.
    """

    class Meta:
        name = "ClassOfUse_ValueStructure"

    fare_class: FareClassEnumeration | None = field(
        default=None,
        metadata={
            "name": "FareClass",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
