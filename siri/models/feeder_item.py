from __future__ import annotations

from dataclasses import dataclass

from siri.models.abstract_feeder_item_structure import (
    AbstractFeederItemStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FeederItem(AbstractFeederItemStructure):
    """
    Fedder/Fetcher SERVICE JOURNEY INTERCHANGE Activity.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
