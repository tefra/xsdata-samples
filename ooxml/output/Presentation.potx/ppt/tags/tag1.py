from ooxml.models.ct_string_tag import CtStringTag
from ooxml.models.tag_lst import TagLst


obj = TagLst(
    tag=[
        CtStringTag(
            name='VCT-BODYINDENTATION',
            val='0;27;36;58.5;72;90;108;126;144;162;'
        ),
        CtStringTag(
            name='VCT-BULLETVISIBILITY',
            val='G*****'
        ),
    ]
)
