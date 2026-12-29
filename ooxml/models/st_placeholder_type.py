from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StPlaceholderType(StrEnum):
    TITLE = "title"
    BODY = "body"
    CTR_TITLE = "ctrTitle"
    SUB_TITLE = "subTitle"
    DT = "dt"
    SLD_NUM = "sldNum"
    FTR = "ftr"
    HDR = "hdr"
    OBJ = "obj"
    CHART = "chart"
    TBL = "tbl"
    CLIP_ART = "clipArt"
    DGM = "dgm"
    MEDIA = "media"
    SLD_IMG = "sldImg"
    PIC = "pic"
