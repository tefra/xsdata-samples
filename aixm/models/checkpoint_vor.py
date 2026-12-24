from __future__ import annotations

from dataclasses import dataclass

from aixm.models.checkpoint_vortype import CheckpointVortype

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CheckpointVor(CheckpointVortype):
    class Meta:
        name = "CheckpointVOR"
        namespace = "http://www.aixm.aero/schema/5.1.1"
