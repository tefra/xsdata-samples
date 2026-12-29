from __future__ import annotations

from dataclasses import dataclass, field

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .derived_view_structure import DerivedViewStructure
from .multilingual_string import MultilingualString
from .public_code_structure import PublicCodeStructure
from .stop_place_ref import StopPlaceRef
from .stop_type_enumeration import StopTypeEnumeration
from .taxi_rank_ref import TaxiRankRef
from .type_of_place_refs_rel_structure import TypeOfPlaceRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPlaceDerivedViewStructure(DerivedViewStructure):
    """
    Type for STOP PLACE VIEW.

    Attributes:
        stop_place_ref:
        name: Name of STOP PLACE.
        place_types: Classification of PLACE.
        short_name: Name of STOP PLACE.
        public_code: Short public code for passengers to use when
            uniquely identifying the stop by SMS and other self-service
            channels.
        stop_place_type: Type of STOP PLACE.
        transport_mode: Primary PT MODE.
    """

    class Meta:
        name = "StopPlace_DerivedViewStructure"

    stop_place_ref: TaxiRankRef | StopPlaceRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TaxiRankRef",
                    "type": TaxiRankRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "StopPlaceRef",
                    "type": StopPlaceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    place_types: TypeOfPlaceRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "placeTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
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
    stop_place_type: StopTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "StopPlaceType",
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
