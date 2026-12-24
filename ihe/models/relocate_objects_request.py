from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.adhoc_query import AdhocQuery
from ihe.models.object_ref_type import ObjectRefType
from ihe.models.registry_request_type import RegistryRequestType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:lcm:3.0"


@dataclass(kw_only=True)
class RelocateObjectsRequest(RegistryRequestType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:lcm:3.0"

    adhoc_query: AdhocQuery = field(
        metadata={
            "name": "AdhocQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        }
    )
    source_registry: ObjectRefType = field(
        metadata={
            "name": "SourceRegistry",
            "type": "Element",
        }
    )
    destination_registry: ObjectRefType = field(
        metadata={
            "name": "DestinationRegistry",
            "type": "Element",
        }
    )
    owner_at_source: ObjectRefType = field(
        metadata={
            "name": "OwnerAtSource",
            "type": "Element",
        }
    )
    owner_at_destination: ObjectRefType = field(
        metadata={
            "name": "OwnerAtDestination",
            "type": "Element",
        }
    )
