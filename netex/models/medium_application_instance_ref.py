from __future__ import annotations

from dataclasses import dataclass

from .medium_application_instance_ref_structure import (
    MediumApplicationInstanceRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MediumApplicationInstanceRef(MediumApplicationInstanceRefStructure):
    """
    Reference to a MEDIUM APPLICATION INSTANCE. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
