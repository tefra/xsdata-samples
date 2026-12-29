from ooxml.models.ct_rst import CtRst
from ooxml.models.sst import Sst


obj = Sst(
    si=[
        CtRst(
            t='Here is some content on a template worksheet'
        ),
    ],
    count=1,
    unique_count=1
)
