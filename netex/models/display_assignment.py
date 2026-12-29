from __future__ import annotations

from dataclasses import dataclass, field

from .display_assignment_version_structure import (
    DisplayAssignmentVersionStructure,
)
from .name_of_class import NameOfClass
from .status_enumeration import StatusEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DisplayAssignment(DisplayAssignmentVersionStructure):
    """
    The assignment of one STOP POINT and one JOURNEY PATTERN to a PASSENGER
    INFORMATION EQUIPMENT, specifying that information on this STOP POINT
    and this JOURNEY PATTERN will be provided (e.g. displayed, printed).

    Attributes:
        name_of_class: Name of Class of the ENTITY. Allows reflection.
            Fixed for each ENTITY type.
        data_source_ref: Name of source of the data.
        status: Whether ENTITY is currently in use. Default is "active".
        derived_from_version_ref: Version of this object from which this
            version of ENTITY was derived.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    name_of_class: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "nameOfClass",
            "type": "Attribute",
        },
    )
    data_source_ref: str | None = field(
        default=None,
        metadata={
            "name": "dataSourceRef",
            "type": "Attribute",
        },
    )
    status: StatusEnumeration = field(
        default=StatusEnumeration.ACTIVE,
        metadata={
            "type": "Attribute",
        },
    )
    derived_from_version_ref: str | None = field(
        default=None,
        metadata={
            "name": "derivedFromVersionRef",
            "type": "Attribute",
        },
    )
