from __future__ import annotations

from dataclasses import dataclass, field

from .contact_details_structure import ContactDetailsStructure
from .contact_type_enumeration import ContactTypeEnumeration
from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ContactVersionStructure(DataManagedObjectStructure):
    """
    Type for a CONTACT.

    Attributes:
        name: The name of the CONTACT.
        contact_details: Contact details for CONTACT.
        contact_type: Classification of ContactType. Used for arbitrary
            documentation.
    """

    class Meta:
        name = "Contact_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    contact_details: ContactDetailsStructure | None = field(
        default=None,
        metadata={
            "name": "ContactDetails",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    contact_type: ContactTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "ContactType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
