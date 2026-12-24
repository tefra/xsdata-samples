from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_feature_type import AbstractFeatureType
from aixm.models.domain_set import DomainSet
from aixm.models.grid_domain import GridDomain
from aixm.models.multi_curve_domain import MultiCurveDomain
from aixm.models.multi_point_domain import MultiPointDomain
from aixm.models.multi_solid_domain import MultiSolidDomain
from aixm.models.multi_surface_domain import MultiSurfaceDomain
from aixm.models.range_set import RangeSet
from aixm.models.rectified_grid_domain import RectifiedGridDomain

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractCoverageType(AbstractFeatureType):
    """
    The base type for coverages is gml:AbstractCoverageType.

    The basic elements of a coverage can be seen in this content model: the
    coverage contains gml:domainSet and gml:rangeSet properties. The
    gml:domainSet property describes the domain of the coverage and the
    gml:rangeSet property describes the range of the coverage.
    """

    choice: (
        RectifiedGridDomain
        | GridDomain
        | MultiSolidDomain
        | MultiSurfaceDomain
        | MultiCurveDomain
        | MultiPointDomain
        | DomainSet
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "rectifiedGridDomain",
                    "type": RectifiedGridDomain,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "gridDomain",
                    "type": GridDomain,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "multiSolidDomain",
                    "type": MultiSolidDomain,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "multiSurfaceDomain",
                    "type": MultiSurfaceDomain,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "multiCurveDomain",
                    "type": MultiCurveDomain,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "multiPointDomain",
                    "type": MultiPointDomain,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "domainSet",
                    "type": DomainSet,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    range_set: RangeSet = field(
        metadata={
            "name": "rangeSet",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
