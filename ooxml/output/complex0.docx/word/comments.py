from ooxml.models.comments_1 import Comments1
from ooxml.models.ct_acc import CtR2
from ooxml.models.ct_br import CtBr
from ooxml.models.ct_comment_1 import CtComment1
from ooxml.models.ct_fld_char import CtFldChar
from ooxml.models.ct_p import CtP
from ooxml.models.ct_ppr import CtPpr
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.space_value import SpaceValue
from ooxml.models.st_fld_char_type import StFldCharType


obj = Comments1(
    comment=[
        CtComment1(
            id=0,
            author='jafletch',
            choice=[
                CtP(
                    p_pr=CtPpr(
                        p_style=CtString2(
                            val='CommentText'
                        )
                    ),
                    choice=[
                        CtR2(
                            choice=[
                                CtFldChar(
                                    fld_char_type=StFldCharType.BEGIN
                                ),
                            ]
                        ),
                        CtR2(
                            choice=[
                                CtR2.InstrText(
                                    value='PAGE \\# "\'Page: \'#\''
                                ),
                            ]
                        ),
                        CtR2(
                            choice=[
                                CtBr(

                                ),
                                CtR2.InstrText(
                                    value='\'"'
                                ),
                            ]
                        ),
                        CtR2(
                            r_pr=CtRpr2(
                                choice=[
                                    CtString2(
                                        val='CommentReference'
                                    ),
                                ]
                            ),
                            choice=[
                                CtR2.InstrText(
                                    value='  ',
                                    space=SpaceValue.PRESERVE
                                ),
                            ]
                        ),
                        CtR2(
                            choice=[
                                CtFldChar(
                                    fld_char_type=StFldCharType.END
                                ),
                            ]
                        ),
                        CtR2(
                            r_pr=CtRpr2(
                                choice=[
                                    CtString2(
                                        val='CommentReference'
                                    ),
                                ]
                            ),
                            choice=[
                                CtR2.AnnotationRef(

                                ),
                            ]
                        ),
                        CtR2(
                            choice=[
                                CtR2.T(
                                    value='A token comment'
                                ),
                            ]
                        ),
                    ],
                    rsid_r=b'\x00\xd5)\x91',
                    rsid_rdefault=b'\x00\xd5)\x91'
                ),
            ],
            initials='jf'
        ),
        CtComment1(
            id=1,
            author='jafletch',
            choice=[
                CtP(
                    p_pr=CtPpr(
                        p_style=CtString2(
                            val='CommentText'
                        )
                    ),
                    choice=[
                        CtR2(
                            choice=[
                                CtFldChar(
                                    fld_char_type=StFldCharType.BEGIN
                                ),
                            ]
                        ),
                        CtR2(
                            choice=[
                                CtR2.InstrText(
                                    value='PAGE \\# "\'Page: \'#\''
                                ),
                            ]
                        ),
                        CtR2(
                            choice=[
                                CtBr(

                                ),
                                CtR2.InstrText(
                                    value='\'"'
                                ),
                            ]
                        ),
                        CtR2(
                            r_pr=CtRpr2(
                                choice=[
                                    CtString2(
                                        val='CommentReference'
                                    ),
                                ]
                            ),
                            choice=[
                                CtR2.InstrText(
                                    value='  ',
                                    space=SpaceValue.PRESERVE
                                ),
                            ]
                        ),
                        CtR2(
                            choice=[
                                CtFldChar(
                                    fld_char_type=StFldCharType.END
                                ),
                            ]
                        ),
                        CtR2(
                            r_pr=CtRpr2(
                                choice=[
                                    CtString2(
                                        val='CommentReference'
                                    ),
                                ]
                            ),
                            choice=[
                                CtR2.AnnotationRef(

                                ),
                            ]
                        ),
                        CtR2(
                            choice=[
                                CtR2.T(
                                    value='Another comment'
                                ),
                            ]
                        ),
                    ],
                    rsid_r=b'\x00\xd5)\x91',
                    rsid_rdefault=b'\x00\xd5)\x91'
                ),
            ],
            initials='jf'
        ),
    ]
)
