from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_aggregate_information_type import (
    MdAggregateInformationType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdAggregateInformation(MdAggregateInformationType):
    class Meta:
        name = "MD_AggregateInformation"
        namespace = "http://www.isotc211.org/2005/gmd"
