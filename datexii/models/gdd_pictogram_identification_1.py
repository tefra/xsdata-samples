from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.gdd_service_category_enum_3 import GddServiceCategoryEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class GddPictogramIdentification1:
    class Meta:
        name = "GddPictogramIdentification"

    country: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "max_length": 2,
        }
    )
    service_category: GddServiceCategoryEnum3 = field(
        metadata={
            "name": "serviceCategory",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    pictogram_category_code: int = field(
        metadata={
            "name": "pictogramCategoryCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_inclusive": 1,
        }
    )
    gdd_pictogram_identification_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_gddPictogramIdentificationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
