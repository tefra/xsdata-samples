from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_object_type import AbstractObjectType
from aixm.models.ci_date_type_code_property_type import (
    CiDateTypeCodePropertyType,
)
from aixm.models.date_property_type import DatePropertyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class CiDateType(AbstractObjectType):
    class Meta:
        name = "CI_Date_Type"

    date: DatePropertyType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    date_type: CiDateTypeCodePropertyType = field(
        metadata={
            "name": "dateType",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
