from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.street_works_type_enum_2 import StreetWorksTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/urbanExtensions"


@dataclass(kw_only=True)
class StreetWorks:
    street_works_type: StreetWorksTypeEnum2 = field(
        metadata={
            "name": "streetWorksType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        }
    )
