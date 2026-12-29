from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_track_change import CtTrackChange
from ooxml.models.st_annotation_vmerge import StAnnotationVmerge

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtCellMergeTrackChange(CtTrackChange):
    class Meta:
        name = "CT_CellMergeTrackChange"

    v_merge: StAnnotationVmerge | None = field(
        default=None,
        metadata={
            "name": "vMerge",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    v_merge_orig: StAnnotationVmerge | None = field(
        default=None,
        metadata={
            "name": "vMergeOrig",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
