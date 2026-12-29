from ooxml.models.ct_revision_custom_view import CtRevisionCustomView
from ooxml.models.revisions import Revisions
from ooxml.models.st_revision_action import StRevisionAction


obj = Revisions(
    choice=[
        CtRevisionCustomView(
            guid='{65DF1570-0AD3-41CD-B168-21710110C642}',
            action=StRevisionAction.DELETE
        ),
        CtRevisionCustomView(
            guid='{65DF1570-0AD3-41CD-B168-21710110C642}',
            action=StRevisionAction.ADD
        ),
    ]
)
