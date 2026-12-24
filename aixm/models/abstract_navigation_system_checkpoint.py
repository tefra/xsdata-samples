from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_navigation_system_checkpoint_type import (
    AbstractNavigationSystemCheckpointType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractNavigationSystemCheckpoint(
    AbstractNavigationSystemCheckpointType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
