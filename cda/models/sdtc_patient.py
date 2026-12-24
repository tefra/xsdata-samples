from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.ii import Ii

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class SdtcPatient:
    id: Ii = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        }
    )
