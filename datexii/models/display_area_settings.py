from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class DisplayAreaSettings:
    is_blank: bool | None = field(
        default=None,
        metadata={
            "name": "isBlank",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    legally_binding: bool | None = field(
        default=None,
        metadata={
            "name": "legallyBinding",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    legal_basis: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "legalBasis",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    display_area_settings_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_displayAreaSettingsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
