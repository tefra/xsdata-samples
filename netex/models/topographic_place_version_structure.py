from __future__ import annotations

from dataclasses import dataclass, field

from .accesses_rel_structure import AccessesRelStructure
from .country_ref import CountryRef
from .country_refs_rel_structure import CountryRefsRelStructure
from .place_version_structure import PlaceVersionStructure
from .topographic_place_descriptor_versioned_child_structure import (
    TopographicPlaceDescriptorVersionedChildStructure,
)
from .topographic_place_descriptors_rel_structure import (
    TopographicPlaceDescriptorsRelStructure,
)
from .topographic_place_ref_structure import TopographicPlaceRefStructure
from .topographic_place_refs_rel_structure import (
    TopographicPlaceRefsRelStructure,
)
from .topographic_place_type_enumeration import TopographicPlaceTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TopographicPlaceVersionStructure(PlaceVersionStructure):
    """
    Type for a TOPOGRAPHIC PLACE.

    Attributes:
        iso_code: ISO 3166-2 code for subdivision of a country if
            relevant. E.g. GB-CAM.
        descriptor: Structured text descriptor of TOPOGRAPHIC PLACE.
        alternative_descriptors: Collection of aliases for the
            TOPOGRAPHIC PLACE.
        topographic_place_type: Classification of the TOPOGRAPHIC PLACE
            as a settlement. Enumerated value.
        place_centre: Whether the TOPOGRAPHIC PLACE is considered to be
            at the centre of a town. Default is false.
        post_code: Post code or partial post code associated with area.
            v1.1
        country_ref:
        other_countries: For TOPOGRAPHIC PLACEs that span borders,
            references to additional COUNTRY or COUNTRIEs that place
            lies in.
        parent_topographic_place_ref: Parent TOPOGRAPHIC PLACE.
            Reference to another TOPOGRAPHIC PLACE that contains the
            child TOPOGRAPHIC PLACE completely. Must not be cyclic.
        adjacent_places: TOPOGRAPHIC PLACEs which are adjacent to the
            TOPOGRAPHIC PLACE. or which partially overlay. N.B. this
            should not be used for spatial containment. Instead the
            Parent Site should be used the TOPOGRAPHIC PLACE which
            completely contain the TOPOGRAPHIC PLACE, and on child
            TOPOGRAPHIC PLACEs for localities completely contained in
            the TOPOGRAPHIC PLACE.
        contained_in: TOPOGRAPHIC PLACEs other than then parent in which
            the place can be regarded as contained. a.
        accesses: ACCESS links to other PLACEs.
    """

    class Meta:
        name = "TopographicPlace_VersionStructure"

    iso_code: str | None = field(
        default=None,
        metadata={
            "name": "IsoCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    descriptor: TopographicPlaceDescriptorVersionedChildStructure = field(
        metadata={
            "name": "Descriptor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    alternative_descriptors: TopographicPlaceDescriptorsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "alternativeDescriptors",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    topographic_place_type: TopographicPlaceTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "TopographicPlaceType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    place_centre: bool | None = field(
        default=None,
        metadata={
            "name": "PlaceCentre",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    post_code: str | None = field(
        default=None,
        metadata={
            "name": "PostCode",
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
    other_countries: CountryRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "otherCountries",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parent_topographic_place_ref: TopographicPlaceRefStructure | None = field(
        default=None,
        metadata={
            "name": "ParentTopographicPlaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    adjacent_places: TopographicPlaceRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "adjacentPlaces",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    contained_in: TopographicPlaceRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "containedIn",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accesses: AccessesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
