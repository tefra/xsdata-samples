from __future__ import annotations

from dataclasses import dataclass

from siri.models.status_response_structure import StatusResponseStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ResponseStatus(StatusResponseStructure):
    """
    Contains information about the processing of a an individual service
    subscription - either success info or an error condition. (VDV
    Acknowledgement).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
