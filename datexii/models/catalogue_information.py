from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/faultAndStatus"


@dataclass(kw_only=True)
class CatalogueInformation:
    catalogue_reference_by_oid: str = field(
        metadata={
            "name": "catalogueReferenceByOID",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        }
    )
    catalogue_element: str = field(
        metadata={
            "name": "catalogueElement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
            "max_length": 1024,
        }
    )
    catalogue_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_catalogueInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/faultAndStatus",
        },
    )
