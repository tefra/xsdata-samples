from __future__ import annotations

from dataclasses import dataclass

from aixm.models.multi_solid_type import MultiSolidType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class MultiSolid(MultiSolidType):
    """
    A gml:MultiSolid is defined by one or more gml:AbstractSolids.

    The members of the geometric aggregate may be specified either using
    the "standard" property (gml:solidMember) or the array property
    (gml:solidMembers). It is also valid to use both the "standard" and the
    array properties in the same collection.
    """

    class Meta:
        namespace = "http://www.opengis.net/gml/3.2"
