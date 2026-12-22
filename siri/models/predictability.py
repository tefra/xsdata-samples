from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.predictability_enumeration import PredictabilityEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class Predictability:
    """
    Classification of Predictability status.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: PredictabilityEnumeration = field()
