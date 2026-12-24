from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.adhoc_query import AdhocQuery
from ihe.models.object_ref_list import ObjectRefList
from ihe.models.registry_request_type import RegistryRequestType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:lcm:3.0"


@dataclass(kw_only=True)
class RemoveObjectsRequest(RegistryRequestType):
    """
    The ObjectRefList is the list of refs to the registry entrys being
    removed.
    """

    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:lcm:3.0"

    adhoc_query: AdhocQuery | None = field(
        default=None,
        metadata={
            "name": "AdhocQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    object_ref_list: ObjectRefList | None = field(
        default=None,
        metadata={
            "name": "ObjectRefList",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    deletion_scope: str = field(
        default="urn:oasis:names:tc:ebxml-regrep:DeletionScopeType:DeleteAll",
        metadata={
            "name": "deletionScope",
            "type": "Attribute",
        },
    )
