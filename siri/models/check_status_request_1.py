from __future__ import annotations

from dataclasses import dataclass

from siri.models.check_status_request_structure import (
    CheckStatusRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CheckStatusRequest1(CheckStatusRequestStructure):
    """
    Request from Consumer to Producer to check whether services is working.

    Answers a CheckStatusRequest.
    """

    class Meta:
        name = "CheckStatusRequest"
        namespace = "http://www.siri.org.uk/siri"
