from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.verification_status_enumeration import (
    VerificationStatusEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VerificationStatus:
    """
    Classification of verification status - TPEG Pti032.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: VerificationStatusEnumeration = field()
