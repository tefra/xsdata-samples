from __future__ import annotations

from dataclasses import dataclass

from aixm.models.user_defined_csproperty_type import UserDefinedCspropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class UserDefinedCs2(UserDefinedCspropertyType):
    """
    gml:userDefinedCS is an association role to the user defined coordinate
    system used by this CRS.
    """

    class Meta:
        name = "userDefinedCS"
        namespace = "http://www.opengis.net/gml/3.2"
