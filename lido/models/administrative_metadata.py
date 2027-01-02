from __future__ import annotations

from dataclasses import dataclass

from lido.models.administrative_metadata_complex_type import (
    AdministrativeMetadataComplexType,
)

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class AdministrativeMetadata(AdministrativeMetadataComplexType):
    """
    Aggregates the administrative metadata for an object/work record.

    Repeated once for each language for multilingual resources.

    Please note that the repeatability can vary depending on whether the
    element is used as root element (not repeatable) or as a child element
    (repeatable).

    Administrative Metadata.
    """

    class Meta:
        name = "administrativeMetadata"
        namespace = "http://www.lido-schema.org"
