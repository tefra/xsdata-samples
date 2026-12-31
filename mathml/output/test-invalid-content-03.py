from mathml.models.org.w3.pkg_1998.math.math_ml import Annotation
from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Cn
from mathml.models.org.w3.pkg_1998.math.math_ml import Lowlimit
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import SemanticsContexpSemantics
from mathml.models.org.w3.pkg_1998.math.math_ml import Sum
from mathml.models.org.w3.pkg_1998.math.math_ml import Uplimit


obj = Math(
    choice=[
        Apply(
            choice=[
                Sum(

                ),
                SemanticsContexpSemantics(
                    choice=Cn(
                        content=[
                            '2',
                        ]
                    ),
                    annotation_or_annotation_xml=[
                        Annotation(
                            content=[
                                'testing semantics',
                            ]
                        ),
                    ]
                ),
                Lowlimit(
                    choice=Ci(
                        content=[
                            'a',
                        ]
                    )
                ),
                Uplimit(
                    choice=Ci(
                        content=[
                            'b',
                        ]
                    )
                ),
                Apply(
                    choice=[
                        Ci(
                            content=[
                                'f',
                            ]
                        ),
                        Ci(
                            content=[
                                'x',
                            ]
                        ),
                    ]
                ),
            ]
        ),
    ]
)
