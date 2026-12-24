from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class GddPictogramAttributes:
    attributes: bytes = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "format": "base64",
        }
    )
    gdd_pictogram_attributes_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_gddPictogramAttributesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
