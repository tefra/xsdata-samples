from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_object_type import AbstractObjectType
from aixm.models.integer_property_type import IntegerPropertyType
from aixm.models.unlimited_integer_property_type import (
    UnlimitedIntegerPropertyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class MultiplicityRangeType(AbstractObjectType):
    """
    A component of a multiplicity, consisting of an non-negative lower
    bound, and a potentially infinite upper bound.
    """

    class Meta:
        name = "MultiplicityRange_Type"

    lower: IntegerPropertyType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gco",
        }
    )
    upper: UnlimitedIntegerPropertyType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gco",
        }
    )
