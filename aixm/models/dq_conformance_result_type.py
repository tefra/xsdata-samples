from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_dq_result_type import AbstractDqResultType
from aixm.models.boolean_property_type_2 import BooleanPropertyType2
from aixm.models.character_string_property_type import (
    CharacterStringPropertyType,
)
from aixm.models.md_identifier_type import CiCitationPropertyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqConformanceResultType(AbstractDqResultType):
    """
    quantitative_result from Quality Procedures - - renamed to remove
    implied use limitiation.
    """

    class Meta:
        name = "DQ_ConformanceResult_Type"

    specification: CiCitationPropertyType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    explanation: CharacterStringPropertyType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    pass_value: BooleanPropertyType2 = field(
        metadata={
            "name": "pass",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
