from __future__ import annotations

from dataclasses import dataclass, field

from .accessibility_assessment_versioned_child_structure import (
    AccessibilityAssessmentVersionedChildStructure,
)
from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .parking_ref import ParkingRef
from .point_of_interest_ref import PointOfInterestRef
from .public_code_structure import PublicCodeStructure
from .recharging_station_ref import RechargingStationRef
from .service_site_ref import ServiceSiteRef
from .site_ref import SiteRef
from .stop_place_ref import StopPlaceRef
from .taxi_rank_ref import TaxiRankRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LevelVersionStructure(DataManagedObjectStructure):
    """
    Type for a SITE LEVEL.

    Attributes:
        name: Name of LEVEL.
        short_name: Short Name of LEVEL.
        description: Description of LEVEL.
        public_code: Public code for LEVEL.
        public_use: Whether level is for public use.
        relative_level_order: Order of LEVELs. The level numbers are not
            absolute, but only give a relative order within the SITE. 0
            should be the ground floor, even when it is often difficult
            to determine which one that is in a complex structure.
            Complex buildings can be modelled with multiple SITEs and
            referenced by SiteRef. +v2.0
        accessibility_assessment: Accessibility values associated with
            LEVEL.
        all_areas_wheelchair_accessible: Whether all areas of the LEVEL
            are wheelchair accessible.
        parking_ref_or_site_ref_or_stop_place_ref:
    """

    class Meta:
        name = "Level_VersionStructure"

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
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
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
    public_use: bool | None = field(
        default=None,
        metadata={
            "name": "PublicUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    relative_level_order: int | None = field(
        default=None,
        metadata={
            "name": "RelativeLevelOrder",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accessibility_assessment: (
        AccessibilityAssessmentVersionedChildStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    all_areas_wheelchair_accessible: bool | None = field(
        default=None,
        metadata={
            "name": "AllAreasWheelchairAccessible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    parking_ref_or_site_ref_or_stop_place_ref: (
        RechargingStationRef
        | ParkingRef
        | PointOfInterestRef
        | TaxiRankRef
        | StopPlaceRef
        | ServiceSiteRef
        | SiteRef
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "RechargingStationRef",
                    "type": RechargingStationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ParkingRef",
                    "type": ParkingRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PointOfInterestRef",
                    "type": PointOfInterestRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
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
                {
                    "name": "ServiceSiteRef",
                    "type": ServiceSiteRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SiteRef",
                    "type": SiteRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
