from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlTime

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class TimeType:
    """
    - DictionaryEntryName: Time. Type
    - Version: 2.00
    - Definition: A time.
    - PrimitiveType: Time
    """

    value: XmlTime = field()
