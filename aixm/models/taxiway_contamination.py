from __future__ import annotations

from dataclasses import dataclass

from aixm.models.taxiway_contamination_type import TaxiwayContaminationType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiwayContamination(TaxiwayContaminationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
