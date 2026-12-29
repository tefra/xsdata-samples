from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StViewType(StrEnum):
    SLD_VIEW = "sldView"
    SLD_MASTER_VIEW = "sldMasterView"
    NOTES_VIEW = "notesView"
    HANDOUT_VIEW = "handoutView"
    NOTES_MASTER_VIEW = "notesMasterView"
    OUTLINE_VIEW = "outlineView"
    SLD_SORTER_VIEW = "sldSorterView"
    SLD_THUMBNAIL_VIEW = "sldThumbnailView"
