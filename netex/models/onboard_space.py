from __future__ import annotations

from dataclasses import dataclass

from .onboard_space_version_structure import OnboardSpaceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnboardSpace(OnboardSpaceVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"
