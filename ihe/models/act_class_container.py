from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class ActClassContainer(StrEnum):
    """
    abstDomain: A19445 (C-0-T11527-S13856-A19445-cpt).
    """

    DOCCLIN = "DOCCLIN"
    CDALVLONE = "CDALVLONE"
    DOC = "DOC"
    COMPOSITION = "COMPOSITION"
    ENTRY = "ENTRY"
    CLUSTER = "CLUSTER"
    BATTERY = "BATTERY"
    EXTRACT = "EXTRACT"
    EHR = "EHR"
    ORGANIZER = "ORGANIZER"
    CATEGORY = "CATEGORY"
    DOCBODY = "DOCBODY"
    DOCSECT = "DOCSECT"
    TOPIC = "TOPIC"
    FOLDER = "FOLDER"
