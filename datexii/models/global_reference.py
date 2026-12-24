from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class GlobalReference:
    external_publication_identifier: str | None = field(
        default=None,
        metadata={
            "name": "externalPublicationIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
            "max_length": 1024,
        },
    )
    external_publisher: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "externalPublisher",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    global_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_globalReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
