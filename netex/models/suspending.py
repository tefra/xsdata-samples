from __future__ import annotations

from dataclasses import dataclass, field

from .suspending_version_structure import SuspendingVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Suspending(SuspendingVersionStructure):
    """
    Conditions governing suspension of a FARE PRODUCT, e.g. period pass or
    subscription.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
