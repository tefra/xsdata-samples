from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class BrandingRefStructure:
    """
    Type for reference to a BRANDING. (since SIRI 2.1).
    """

    value: str = field()
