from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from .containment_enumeration import ContainmentEnumeration
from .mandatory_enumeration import MandatoryEnumeration
from .modification_set_enumeration import ModificationSetEnumeration
from .relationship_ref import RelationshipRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ClassRelationshipInFrameStructure:
    """
    Type for Relationship of Class of Entity.

    Attributes:
        relationship_ref:
        mandatory: Whether relationship is required, optional or not
            allowed.
        containment: Whether reference elements can be inline or by
            reference. This is constrained by schema usage.
        modification_set: Whether contained elements must be whole set
            or can be just a Delta.
        name: Name of attribute in CLASS IN REPOSITORY.
    """

    relationship_ref: RelationshipRef = field(
        metadata={
            "name": "RelationshipRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    mandatory: MandatoryEnumeration | None = field(
        default=None,
        metadata={
            "name": "Mandatory",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "optional",
        },
    )
    containment: ContainmentEnumeration | None = field(
        default=None,
        metadata={
            "name": "Containment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "both",
        },
    )
    modification_set: ModificationSetEnumeration | None = field(
        default=None,
        metadata={
            "name": "ModificationSet",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name: QName | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
