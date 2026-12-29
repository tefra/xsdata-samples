from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import JsonResultTypeEnumeration
from spring.models.org.springframework.schema.integration import ObjectToJsonTransformer
from spring.models.org.springframework.schema.integration import SpelPropertyAccessors


obj = Beans(
    choice=[
        Bean(
            id='integrationGlobalProperties',
            choice=[
                Property(
                    name='readOnlyHeaders',
                    value_attribute='contentType,foo'
                ),
            ],
            class_value='org.springframework.integration.context.IntegrationProperties'
        ),
        ObjectToJsonTransformer(
            id='defaultTransformer',
            input_channel='defaultObjectMapperInput'
        ),
        ObjectToJsonTransformer(
            content_type='',
            id='emptyContentTypeTransformer',
            input_channel='customObjectMapperInput'
        ),
        ObjectToJsonTransformer(
            content_type='text/xml',
            id='overriddenContentTypeTransformer',
            input_channel='customObjectMapperInput'
        ),
        ObjectToJsonTransformer(
            object_mapper='customJsonObjectMapper',
            id='customJsonObjectMapperTransformer',
            input_channel='customJsonObjectMapperInput'
        ),
        ObjectToJsonTransformer(
            result_type=JsonResultTypeEnumeration.NODE,
            id='jsonNodeTransformer',
            input_channel='jsonNodeInput'
        ),
        Bean(
            id='customJsonObjectMapper',
            class_value='org.springframework.integration.json.ObjectToJsonTransformerParserTests$CustomJsonObjectMapper'
        ),
        SpelPropertyAccessors(
            bean_or_ref=[
                Bean(
                    id='json',
                    class_value='org.springframework.integration.json.JacksonPropertyAccessor'
                ),
            ]
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
