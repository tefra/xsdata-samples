from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.named_area import NamedArea
from datexii.models.nuts_code_type_enum_2 import NutsCodeTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class NutsNamedArea(NamedArea):
    nuts_code_type: NutsCodeTypeEnum2 = field(
        metadata={
            "name": "nutsCodeType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    nuts_code: str = field(
        metadata={
            "name": "nutsCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 5,
        }
    )
    nuts_named_area_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_nutsNamedAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
