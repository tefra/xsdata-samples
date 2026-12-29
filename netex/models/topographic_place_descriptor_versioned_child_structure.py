from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString
from .topographic_place_ref import TopographicPlaceRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TopographicPlaceDescriptorVersionedChildStructure(
    VersionedChildStructure
):
    """
    Type for a TOPOGRAPHIC PLACE DESCRIPTOR.

    Attributes:
        name: Name of the TOPOGRAPHIC PLACE.
        short_name: Short name for TOPOGRAPHIC PLACE to be used when
            qualifying children.
        qualify: Qualifier to use when presenting name to distinguish it
            from other similarly named elements.
    """

    class Meta:
        name = "TopographicPlaceDescriptor_VersionedChildStructure"

    name: MultilingualString = field(
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    qualify: (
        TopographicPlaceDescriptorVersionedChildStructure.Qualify | None
    ) = field(
        default=None,
        metadata={
            "name": "Qualify",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

    @dataclass(kw_only=True)
    class Qualify:
        """
        Attributes:
            qualifier_name: Qualifying name. Place name characters only
                allowed.
            topographic_place_ref:
        """

        qualifier_name: MultilingualString = field(
            metadata={
                "name": "QualifierName",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            }
        )
        topographic_place_ref: TopographicPlaceRef | None = field(
            default=None,
            metadata={
                "name": "TopographicPlaceRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
