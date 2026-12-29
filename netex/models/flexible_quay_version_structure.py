from __future__ import annotations

from dataclasses import dataclass, field

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .alternative_names_rel_structure import AlternativeNamesRelStructure
from .flexible_stop_place_ref import FlexibleStopPlaceRef
from .multilingual_string import MultilingualString
from .place_version_structure import PlaceVersionStructure
from .public_code_structure import PublicCodeStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleQuayVersionStructure(PlaceVersionStructure):
    """
    Type for FLEXIBLE QUAY.

    Attributes:
        name_suffix: Further suffix to name that may be used in some
            contexts.
        alternative_names: Alternative names.
        flexible_stop_place_ref:
        transport_mode: Primary PT MODE.
        boarding_use: Whether space can be used for boarding or en route
            to boarding. Default is true.
        alighting_use: Whether space can be used for alighting or en
            route to boarding. Default is true.
        public_code: Public identifier code of FLEXIBLE QUAY.
    """

    class Meta:
        name = "FlexibleQuay_VersionStructure"

    name_suffix: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "NameSuffix",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    alternative_names: AlternativeNamesRelStructure | None = field(
        default=None,
        metadata={
            "name": "alternativeNames",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    flexible_stop_place_ref: FlexibleStopPlaceRef | None = field(
        default=None,
        metadata={
            "name": "FlexibleStopPlaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    transport_mode: AllPublicTransportModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "TransportMode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    boarding_use: bool | None = field(
        default=None,
        metadata={
            "name": "BoardingUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    alighting_use: bool | None = field(
        default=None,
        metadata={
            "name": "AlightingUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
