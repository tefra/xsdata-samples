from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class WorkflowStatusEnumeration(StrEnum):
    """
    Values for Entry Status.
    """

    DRAFT = "draft"
    PENDING_APPROVAL = "pendingApproval"
    APPROVED_DRAFT = "approvedDraft"
    OPEN = "open"
    PUBLISHED = "published"
    CLOSING = "closing"
    CLOSED = "closed"
