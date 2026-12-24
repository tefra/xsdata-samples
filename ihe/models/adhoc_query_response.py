from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_list_type import RegistryObjectList
from ihe.models.registry_response_type import RegistryResponseType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class AdhocQueryResponse(RegistryResponseType):
    """
    The response includes a RegistryObjectList which has zero or more
    RegistryObjects that match the query specified in AdhocQueryRequest.
    """

    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"

    registry_object_list: RegistryObjectList = field(
        metadata={
            "name": "RegistryObjectList",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        }
    )
    start_index: int = field(
        default=0,
        metadata={
            "name": "startIndex",
            "type": "Attribute",
        },
    )
    total_result_count: int | None = field(
        default=None,
        metadata={
            "name": "totalResultCount",
            "type": "Attribute",
        },
    )
