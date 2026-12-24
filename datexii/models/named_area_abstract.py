from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class NamedAreaabstract:
    class Meta:
        name = "NamedArea"

    datex2_eu_schema_3_common_named_area_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_namedAreaExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/common",
            },
        )
    )
