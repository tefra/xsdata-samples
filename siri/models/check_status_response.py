from __future__ import annotations

from dataclasses import dataclass

from siri.models.check_status_response_structure import (
    CheckStatusResponseStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CheckStatusResponse(CheckStatusResponseStructure):
    """
    Response from Producer to Consumer to inform whether services is
    working.

    Answers a CheckStatusRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
