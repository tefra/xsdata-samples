from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_list_type import RegistryObjectList
from ihe.models.registry_request_type import RegistryRequestType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:lcm:3.0"


@dataclass(kw_only=True)
class UpdateObjectsRequest(RegistryRequestType):
    """
    The UpdateObjectsRequest allows one to update a list of RegistryObject
    elements.

    Each RegistryEntry element provides metadata for a single submitted
    object. Note that the repository item being submitted is in a separate
    document that is not in this DTD. The ebXML Messaging Services
    Specfication defines packaging, for submission, of the metadata of a
    repository item with the repository item itself. The value of the id
    attribute of the ExtrinsicObject element must be the same as the
    xlink:href attribute within the Reference element within the Manifest
    element of the MessageHeader.
    """

    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:lcm:3.0"

    registry_object_list: RegistryObjectList = field(
        metadata={
            "name": "RegistryObjectList",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        }
    )
