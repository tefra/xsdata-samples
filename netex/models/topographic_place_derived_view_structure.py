from __future__ import annotations

from dataclasses import dataclass, field

from .country_ref import CountryRef
from .derived_view_structure import DerivedViewStructure
from .multilingual_string import MultilingualString
from .topographic_place_ref import TopographicPlaceRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TopographicPlaceDerivedViewStructure(DerivedViewStructure):
    """
    Type for a TOPOGRAPHIC PLACE VIEW.

    Attributes:
        topographic_place_ref:
        name: Name of the TOPOGRAPHIC PLACE.
        short_name: Short name for TOPOGRAPHIC PLACE to be used when
            qualifying children.
        qualifier_name: Qualifying name. Place name characters only
            allowed.
        country_ref:
    """

    class Meta:
        name = "TopographicPlace_DerivedViewStructure"

    topographic_place_ref: TopographicPlaceRef | None = field(
        default=None,
        metadata={
            "name": "TopographicPlaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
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
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    qualifier_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "QualifierName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    country_ref: CountryRef | None = field(
        default=None,
        metadata={
            "name": "CountryRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
