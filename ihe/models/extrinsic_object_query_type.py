from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.filter_type import FilterType
from ihe.models.registry_object_query_type import RegistryObjectQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class ExtrinsicObjectQueryType(RegistryObjectQueryType):
    content_version_info_filter: FilterType | None = field(
        default=None,
        metadata={
            "name": "ContentVersionInfoFilter",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
