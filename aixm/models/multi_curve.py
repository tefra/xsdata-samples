from __future__ import annotations

from dataclasses import dataclass

from aixm.models.multi_curve_type import MultiCurveType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MultiCurve(MultiCurveType):
    """
    A gml:MultiCurve is defined by one or more gml:AbstractCurves.

    The members of the geometric aggregate may be specified either using
    the "standard" property (gml:curveMember) or the array property
    (gml:curveMembers). It is also valid to use both the "standard" and the
    array properties in the same collection.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
