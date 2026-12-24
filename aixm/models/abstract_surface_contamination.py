from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_surface_contamination_type import (
    AbstractSurfaceContaminationType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractSurfaceContamination(AbstractSurfaceContaminationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
