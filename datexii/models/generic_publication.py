from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class GenericPublication(PayloadPublication):
    generic_publication_name: str = field(
        metadata={
            "name": "genericPublicationName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        }
    )
    generic_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_genericPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
