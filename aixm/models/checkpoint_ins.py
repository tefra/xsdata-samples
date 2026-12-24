from __future__ import annotations

from dataclasses import dataclass

from aixm.models.checkpoint_instype import CheckpointInstype

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CheckpointIns(CheckpointInstype):
    class Meta:
        name = "CheckpointINS"
        namespace = "http://www.aixm.aero/schema/5.1.1"
