from __future__ import annotations

from dataclasses import dataclass, field

from .activation_point_ref_structure import ActivationPointRefStructure
from .link_version_structure import LinkVersionStructure
from .type_of_activation_ref import TypeOfActivationRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ActivationLinkVersionStructure(LinkVersionStructure):
    """
    Type for an ACTIVATION LINK.

    Attributes:
        type_of_activation_ref:
        from_point_ref: ACTIVATION POINT from which ACTIVATION LINK
            starts.
        to_point_ref: ACTIVATION POINT at which ACTIVATION LINK ends.
    """

    class Meta:
        name = "ActivationLink_VersionStructure"

    type_of_activation_ref: TypeOfActivationRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfActivationRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    from_point_ref: ActivationPointRefStructure = field(
        metadata={
            "name": "FromPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    to_point_ref: ActivationPointRefStructure = field(
        metadata={
            "name": "ToPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
