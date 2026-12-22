from __future__ import annotations

from dataclasses import dataclass

from siri.models.general_message_request_structure import (
    GeneralMessageRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageRequest1(GeneralMessageRequestStructure):
    """
    Request for information about general information messages affecting
    stops, vehicles or services.
    """

    class Meta:
        name = "GeneralMessageRequest"
        namespace = "http://www.siri.org.uk/siri"
