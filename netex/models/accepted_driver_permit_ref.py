from __future__ import annotations

from dataclasses import dataclass

from .accepted_driver_permit_ref_structure import (
    AcceptedDriverPermitRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AcceptedDriverPermitRef(AcceptedDriverPermitRefStructure):
    """
    Reference to an ACCEPTED DRIVER PERMIT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
