from __future__ import annotations

from dataclasses import dataclass, field

from .alternative_names_rel_structure import AlternativeNamesRelStructure
from .group_of_entities_version_structure import (
    GroupOfEntitiesVersionStructure,
)
from .polygon import Polygon
from .projections_rel_structure import ProjectionsRelStructure
from .public_code_structure import PublicCodeStructure
from .simple_point_version_structure import SimplePointVersionStructure
from .site_refs_rel_structure import SiteRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfSitesVersionStructure(GroupOfEntitiesVersionStructure):
    """
    Type for GROUP OF SITES.

    Attributes:
        centroid: Centre Coordinates of ZONE.
        polygon:
        projections: Projections of SITE onto another layer.
        alternative_names: Alternative names.
        public_code: Public code for GROUP OF SITES.
        members: SITEs in a GROUP OF SITEs
    """

    class Meta:
        name = "GroupOfSites_VersionStructure"

    centroid: SimplePointVersionStructure | None = field(
        default=None,
        metadata={
            "name": "Centroid",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    polygon: Polygon | None = field(
        default=None,
        metadata={
            "name": "Polygon",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
    projections: ProjectionsRelStructure | None = field(
        default=None,
        metadata={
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
    public_code: PublicCodeStructure | None = field(
        default=None,
        metadata={
            "name": "PublicCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    members: SiteRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
