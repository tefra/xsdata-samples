from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from ihe.models.simple_filter_type import SimpleFilterType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class DateTimeFilterType(SimpleFilterType):
    value: XmlDateTime = field(
        metadata={
            "type": "Attribute",
        }
    )
