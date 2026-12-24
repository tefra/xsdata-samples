from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_ex_geographic_extent_type import (
    AbstractExGeographicExtentType,
)
from aixm.models.md_identifier_type import MdIdentifierPropertyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class ExGeographicDescriptionType(AbstractExGeographicExtentType):
    class Meta:
        name = "EX_GeographicDescription_Type"

    geographic_identifier: MdIdentifierPropertyType = field(
        metadata={
            "name": "geographicIdentifier",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
