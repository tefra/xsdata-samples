from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class DateTimeType:
    """
    - UniqueID: UNDT000004
    - Acronym: CCT
    - DictionaryEntryName: Date Time. Type
    - Version: 2.01
    - Definition: A particular point in the progression of time together
      with the relevant supplementary information.
    - PrimaryRepresentationTerm: Date Time
    - PrimitiveType: dateTime
    """

    value: XmlDateTime = field()
