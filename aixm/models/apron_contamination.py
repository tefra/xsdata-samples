from __future__ import annotations

from dataclasses import dataclass

from aixm.models.apron_contamination_type import ApronContaminationType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronContamination(ApronContaminationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
