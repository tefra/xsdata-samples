from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_1 import Extensions1
from siri.models.request_structure import RequestStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CheckStatusRequestStructure(RequestStructure):
    """
    Type for check status request.

    :ivar extensions:
    :ivar version: Version number of request.
    """

    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
