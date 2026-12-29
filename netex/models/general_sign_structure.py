from __future__ import annotations

from dataclasses import dataclass, field

from .multilingual_string import MultilingualString
from .sign_content_enumeration import SignContentEnumeration
from .sign_equipment_version_structure import SignEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeneralSignStructure(SignEquipmentVersionStructure):
    """
    Type for an GENERAL SIGN.

    Attributes:
        content: Content of Sign.
        sign_content_type: Classification of content as standard
            category.
    """

    content: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Content",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sign_content_type: SignContentEnumeration | None = field(
        default=None,
        metadata={
            "name": "SignContentType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
