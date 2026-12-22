from __future__ import annotations

from dataclasses import dataclass

from siri.models.targeted_call_structure import TargetedCallStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TargetedCall(TargetedCallStructure):
    """
    Information about the call at the stop.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
