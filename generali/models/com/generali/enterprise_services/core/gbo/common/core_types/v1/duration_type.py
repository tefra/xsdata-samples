from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class DurationType:
    """
    - DictionaryEntryName: Duration. Type
    - Version: 2.00
    - Definition: A time duration, using the standard XML type to support 2
      days or 3 minutes.
    - PrimitiveType: Duration
    """

    value: XmlDuration = field()
