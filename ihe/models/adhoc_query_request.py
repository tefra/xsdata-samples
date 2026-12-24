from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.adhoc_query import AdhocQuery
from ihe.models.registry_request_type import RegistryRequestType
from ihe.models.response_option import ResponseOption

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class AdhocQueryRequest(RegistryRequestType):
    """
    An Ad hoc query request specifies an ad hoc query.
    """

    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"

    response_option: ResponseOption = field(
        metadata={
            "name": "ResponseOption",
            "type": "Element",
        }
    )
    adhoc_query: AdhocQuery = field(
        metadata={
            "name": "AdhocQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        }
    )
    federated: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    federation: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    start_index: int = field(
        default=0,
        metadata={
            "name": "startIndex",
            "type": "Attribute",
        },
    )
    max_results: int = field(
        default=-1,
        metadata={
            "name": "maxResults",
            "type": "Attribute",
        },
    )
