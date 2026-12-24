from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActClassObservation(StrEnum):
    """
    specDomain: S11529 (C-0-T11527-S13856-S11529-cpt).
    """

    CASE = "CASE"
    OUTB = "OUTB"
    COND = "COND"
    GEN = "GEN"
    SEQ = "SEQ"
    SEQVAR = "SEQVAR"
    DETPOL = "DETPOL"
    EXP = "EXP"
    LOC = "LOC"
    PHN = "PHN"
    POL = "POL"
    OBSSER = "OBSSER"
    OBSCOR = "OBSCOR"
    POS = "POS"
    POSACC = "POSACC"
    POSCOORD = "POSCOORD"
    ROIBND = "ROIBND"
    ROIOVL = "ROIOVL"
    SUP = "SUP"
    RTRD = "RTRD"
    TRD = "TRD"
    SFWL = "SFWL"
    LLD = "LLD"
    PRN = "PRN"
    RLD = "RLD"
    SIT = "SIT"
    STN = "STN"
    IMAGING_SUBJECT_ORIENTATION = "_ImagingSubjectOrientation"
    OBS = "OBS"
    CNOD = "CNOD"
    VERIF = "VERIF"
    CLNTRL = "CLNTRL"
    ALRT = "ALRT"
    DGIMG = "DGIMG"
    INVSTG = "INVSTG"
    SPCOBS = "SPCOBS"
