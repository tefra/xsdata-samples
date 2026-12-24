from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from ihe.models.object_ref_list_type import ObjectRefListType
from ihe.models.registry_object_type import RegistryObjectType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class AuditableEventType(RegistryObjectType):
    """
    An Event that forms an audit trail in ebXML Registry.
    """

    affected_objects: ObjectRefListType = field(
        metadata={
            "name": "affectedObjects",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        }
    )
    event_type: str = field(
        metadata={
            "name": "eventType",
            "type": "Attribute",
        }
    )
    timestamp: XmlDateTime = field(
        metadata={
            "type": "Attribute",
        }
    )
    user: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    request_id: str = field(
        metadata={
            "name": "requestId",
            "type": "Attribute",
        }
    )
