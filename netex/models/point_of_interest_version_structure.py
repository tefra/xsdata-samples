from __future__ import annotations

from dataclasses import dataclass, field

from .accesses_rel_structure import AccessesRelStructure
from .navigation_paths_rel_structure import NavigationPathsRelStructure
from .point_of_interest_classifications_views_rel_structure import (
    PointOfInterestClassificationsViewsRelStructure,
)
from .point_of_interest_spaces_rel_structure import (
    PointOfInterestSpacesRelStructure,
)
from .site_path_junctions_rel_structure import SitePathJunctionsRelStructure
from .site_path_links_rel_structure import SitePathLinksRelStructure
from .site_version_structure import SiteVersionStructure
from .topographic_place_refs_rel_structure import (
    TopographicPlaceRefsRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestVersionStructure(SiteVersionStructure):
    """
    Type for a POINT OF INTEREST.

    Attributes:
        classifications: Membership of POI CLASSIFICATIONS.
        spaces: POINT OF INTEREST SPACEs within the POI.
        near_topographic_places: TOPOGRAPHIC PLACEs that are near to the
            POINT OF INTEREST or that contain it.
        path_links: PATH LINKs for SITE.
        path_junctions: PATH JUNCTIONs within the SITE and or between
            the SITE elsewhere.
        accesses: ACCESS links for SITE.
        navigation_paths: NAVIGATION PATHs within the SITE and or
            between the SITE elsewhere.
    """

    class Meta:
        name = "PointOfInterest_VersionStructure"

    classifications: PointOfInterestClassificationsViewsRelStructure | None = (
        field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    spaces: PointOfInterestSpacesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    near_topographic_places: TopographicPlaceRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "nearTopographicPlaces",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    path_links: SitePathLinksRelStructure | None = field(
        default=None,
        metadata={
            "name": "pathLinks",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    path_junctions: SitePathJunctionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "pathJunctions",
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
    navigation_paths: NavigationPathsRelStructure | None = field(
        default=None,
        metadata={
            "name": "navigationPaths",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
