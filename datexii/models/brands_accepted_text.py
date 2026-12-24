from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class BrandsAcceptedText:
    brands_accepted: str = field(
        metadata={
            "name": "brandsAccepted",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
        }
    )
    brands_accepted_text_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_brandsAcceptedTextExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
