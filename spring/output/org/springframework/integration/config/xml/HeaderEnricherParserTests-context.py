from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import HeaderEnricher
from spring.models.org.springframework.schema.integration import UserDefinedHeaderType


obj = Beans(
    choice=[
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    value='bar',
                    name='foo'
                ),
            ],
            id='headerEnricherWithDefaults',
            input_channel='input'
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    value='bar',
                    name='foo'
                ),
            ],
            id='headerEnricherWithSendTimeout',
            send_timeout='1234',
            input_channel='input'
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    value='bar',
                    name='foo'
                ),
            ],
            should_skip_nulls=True,
            id='headerEnricherWithShouldSkipNullsTrue',
            input_channel='input'
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    value='bar',
                    name='foo'
                ),
            ],
            should_skip_nulls=False,
            id='headerEnricherWithShouldSkipNullsFalse',
            input_channel='input'
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    value='1',
                    name='priority'
                ),
            ],
            id='headerEnricherWithPriorityAsString',
            input_channel='input'
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    value='1',
                    type_value='java.lang.Integer',
                    name='priority'
                ),
            ],
            id='headerEnricherWithPriorityAsStringAndType',
            input_channel='input'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
