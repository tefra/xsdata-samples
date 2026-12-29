from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class DateType:
    """
    - UniqueID: UDT000009
    - Acronym: UDT
    - DictionaryEntryName: Date. Type
    - Version: 2.01
    - Definition: A particular point in the progression of time together
      with the relevant supplementary information.
    - PrimitiveType: date
    """

    value: XmlDate = field()
