from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.nuts_code_type_enum_2 import NutsCodeTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class NutsArea:
    nuts_code_type: NutsCodeTypeEnum2 = field(
        metadata={
            "name": "nutsCodeType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    nuts_code: str = field(
        metadata={
            "name": "nutsCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 5,
        }
    )
    nuts_area_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_nutsAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
