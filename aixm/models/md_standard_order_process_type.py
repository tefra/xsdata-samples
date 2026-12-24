from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_object_type import AbstractObjectType
from aixm.models.character_string_property_type import (
    CharacterStringPropertyType,
)
from aixm.models.date_time_property_type import DateTimePropertyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdStandardOrderProcessType(AbstractObjectType):
    """
    Common ways in which the dataset may be obtained or received, and
    related instructions and fee information.
    """

    class Meta:
        name = "MD_StandardOrderProcess_Type"

    fees: CharacterStringPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    planned_available_date_time: DateTimePropertyType | None = field(
        default=None,
        metadata={
            "name": "plannedAvailableDateTime",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    ordering_instructions: CharacterStringPropertyType | None = field(
        default=None,
        metadata={
            "name": "orderingInstructions",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    turnaround: CharacterStringPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
