from __future__ import annotations

from dataclasses import dataclass, field

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .alternative_names_rel_structure import AlternativeNamesRelStructure
from .flexible_areas_group_areas import FlexibleAreasGroupAreas
from .line_refs_rel_structure import LineRefsRelStructure
from .multilingual_string import MultilingualString
from .place_version_structure import PlaceVersionStructure
from .public_code_structure import PublicCodeStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleStopPlaceVersionStructure(PlaceVersionStructure):
    """
    Type for a FLEXIBLE STOP PLACE.

    Attributes:
        name_suffix: Further suffix to name that may be used in some
            contexts.
        alternative_names: Alternative names.
        transport_mode: Primary PT MODE.
        public_code: Short public code for passengers to use when
            uniquely identifying the stop by SMS and other self-service
            channels.
        areas: Areas in FLEXIBLE STOP PLACE.
        lines: Lines for FLEXIBLE STOP PLACE.
    """

    class Meta:
        name = "FlexibleStopPlace_VersionStructure"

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
    transport_mode: AllPublicTransportModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "TransportMode",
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
    areas: FlexibleAreasGroupAreas | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    lines: LineRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
