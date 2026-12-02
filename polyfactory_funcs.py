"""مولّد تلقائياً — مكتبة polyfactory لـ APL.

مصانع بيانات الاختبار.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية polyfactory، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POLYFACTORY_FUNCS = {
    "بولي_فاكتوري_بيتيست_بلوجين_ريجيستير_فيكستور": "polyfactory.pytest_plugin.register_fixture",
    "بولي_فاكتوري_بيتيست_بلوجين_فاكتوري_فيكستور": "polyfactory.pytest_plugin.FactoryFixture",
    "بولي_فاكتوري_بيرسيستينك_اسينك_بيرسيستينك_بروتوكول": "polyfactory.persistence.AsyncPersistenceProtocol",
    "بولي_فاكتوري_بيرسيستينك_اسينك_بيرسيستينك_بروتوكول_ساف": "polyfactory.persistence.AsyncPersistenceProtocol.save",
    "بولي_فاكتوري_بيرسيستينك_اسينك_بيرسيستينك_بروتوكول_ساف_كثير": "polyfactory.persistence.AsyncPersistenceProtocol.save_many",
    "بولي_فاكتوري_بيرسيستينك_تزامن_بيرسيستينك_بروتوكول": "polyfactory.persistence.SyncPersistenceProtocol",
    "بولي_فاكتوري_بيرسيستينك_تزامن_بيرسيستينك_بروتوكول_ساف": "polyfactory.persistence.SyncPersistenceProtocol.save",
    "بولي_فاكتوري_بيرسيستينك_تزامن_بيرسيستينك_بروتوكول_ساف_كثير": "polyfactory.persistence.SyncPersistenceProtocol.save_many",
    "بولي_فاكتوري_ديكوراتورس_بوست_جينيراتيد": "polyfactory.decorators.post_generated",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري": "polyfactory.factories.base.BaseFactory",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_أضف_بروفيدير": "polyfactory.factories.base.BaseFactory.add_provider",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_إنشاء_اسينك": "polyfactory.factories.base.BaseFactory.create_async",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_إنشاء_باتش_اسينك": "polyfactory.factories.base.BaseFactory.create_batch_async",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_إنشاء_باتش_تزامن": "polyfactory.factories.base.BaseFactory.create_batch_sync",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_إنشاء_تزامن": "polyfactory.factories.base.BaseFactory.create_sync",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_إنشاء_فاكتوري": "polyfactory.factories.base.BaseFactory.create_factory",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_باتش": "polyfactory.factories.base.BaseFactory.batch",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_بروسيس_كوارجس": "polyfactory.factories.base.BaseFactory.process_kwargs",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_بروسيس_كوارجس_كوفيراج": "polyfactory.factories.base.BaseFactory.process_kwargs_coverage",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_بويلد": "polyfactory.factories.base.BaseFactory.build",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_بروفيدير_طبّق": "polyfactory.factories.base.BaseFactory.get_provider_map",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_فاكتوري_فيلدس": "polyfactory.factories.base.BaseFactory.get_factory_fields",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_فيلد_قيمة": "polyfactory.factories.base.BaseFactory.get_field_value",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_فيلد_قيمة_كوفيراج": "polyfactory.factories.base.BaseFactory.get_field_value_coverage",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_كونسترينيد_فيلد_قيمة": "polyfactory.factories.base.BaseFactory.get_constrained_field_value",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_موديل_فيلدس": "polyfactory.factories.base.BaseFactory.get_model_fields",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_سيد_عشوائي": "polyfactory.factories.base.BaseFactory.seed_random",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_شاولد_ضبط_فيلد_قيمة": "polyfactory.factories.base.BaseFactory.should_set_field_value",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_شاولد_ضبط_لاشيء_قيمة": "polyfactory.factories.base.BaseFactory.should_set_none_value",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_شاولد_وس_افتراضي_قيمة": "polyfactory.factories.base.BaseFactory.should_use_default_value",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_شاولد_وس_يكسامبل_قيمة": "polyfactory.factories.base.BaseFactory.should_use_example_value",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_كوفيراج": "polyfactory.factories.base.BaseFactory.coverage",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_يس_باتش_فاكتوري_نوع": "polyfactory.factories.base.BaseFactory.is_batch_factory_type",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_يس_سوبورتيد_نوع": "polyfactory.factories.base.BaseFactory.is_supported_type",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_يس_فاكتوري_نوع": "polyfactory.factories.base.BaseFactory.is_factory_type",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_يس_يجنوريد_نوع": "polyfactory.factories.base.BaseFactory.is_ignored_type",
    "بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_يكستراكت_فيلد_بويلد_باراميتيرس": "polyfactory.factories.base.BaseFactory.extract_field_build_parameters",
    "بولي_فاكتوري_فاكتوريس_أساس_بويلد_كونتيكست": "polyfactory.factories.base.BuildContext",
    "بولي_فاكتوري_فاكتوريس_اترس_فاكتوري_اترس_فاكتوري": "polyfactory.factories.attrs_factory.AttrsFactory",
    "بولي_فاكتوري_فاكتوريس_اترس_فاكتوري_اترس_فاكتوري_جلب_موديل_فيلدس": "polyfactory.factories.attrs_factory.AttrsFactory.get_model_fields",
    "بولي_فاكتوري_فاكتوريس_اترس_فاكتوري_اترس_فاكتوري_ريسولف_أنواع": "polyfactory.factories.attrs_factory.AttrsFactory.resolve_types",
    "بولي_فاكتوري_فاكتوريس_اترس_فاكتوري_اترس_فاكتوري_يس_سوبورتيد_نوع": "polyfactory.factories.attrs_factory.AttrsFactory.is_supported_type",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_بويلد_كونتيكست": "polyfactory.factories.pydantic_factory.PydanticBuildContext",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_فيلد_ميتا": "polyfactory.factories.pydantic_factory.PydanticFieldMeta",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_فيلد_ميتا_جلب_كونسترينتس_ميتاداتا": "polyfactory.factories.pydantic_factory.PydanticFieldMeta.get_constraints_metadata",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_فيلد_ميتا_فروم_فيلد_معلومات": "polyfactory.factories.pydantic_factory.PydanticFieldMeta.from_field_info",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_فيلد_ميتا_فروم_موديل_فيلد": "polyfactory.factories.pydantic_factory.PydanticFieldMeta.from_model_field",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_كونسترينتس": "polyfactory.factories.pydantic_factory.PydanticConstraints",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري": "polyfactory.factories.pydantic_factory.ModelFactory",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_بويلد": "polyfactory.factories.pydantic_factory.ModelFactory.build",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_جلب_بروفيدير_طبّق": "polyfactory.factories.pydantic_factory.ModelFactory.get_provider_map",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_جلب_كونسترينيد_فيلد_قيمة": "polyfactory.factories.pydantic_factory.ModelFactory.get_constrained_field_value",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_جلب_موديل_فيلدس": "polyfactory.factories.pydantic_factory.ModelFactory.get_model_fields",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_شاولد_ضبط_فيلد_قيمة": "polyfactory.factories.pydantic_factory.ModelFactory.should_set_field_value",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_كوفيراج": "polyfactory.factories.pydantic_factory.ModelFactory.coverage",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_يس_سوبورتيد_نوع": "polyfactory.factories.pydantic_factory.ModelFactory.is_supported_type",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_يس_كوستوم_روت_فيلد": "polyfactory.factories.pydantic_factory.ModelFactory.is_custom_root_field",
    "بولي_فاكتوري_فاكتوريس_تيبيد_قاموس_فاكتوري_تيبيد_قاموس_فاكتوري": "polyfactory.factories.typed_dict_factory.TypedDictFactory",
    "بولي_فاكتوري_فاكتوريس_تيبيد_قاموس_فاكتوري_تيبيد_قاموس_فاكتوري_جلب_موديل_فيلدس": "polyfactory.factories.typed_dict_factory.TypedDictFactory.get_model_fields",
    "بولي_فاكتوري_فاكتوريس_تيبيد_قاموس_فاكتوري_تيبيد_قاموس_فاكتوري_يس_سوبورتيد_نوع": "polyfactory.factories.typed_dict_factory.TypedDictFactory.is_supported_type",
    "بولي_فاكتوري_فاكتوريس_داتاكلاس_فاكتوري_داتاكلاس_فاكتوري": "polyfactory.factories.dataclass_factory.DataclassFactory",
    "بولي_فاكتوري_فاكتوريس_داتاكلاس_فاكتوري_داتاكلاس_فاكتوري_جلب_موديل_فيلدس": "polyfactory.factories.dataclass_factory.DataclassFactory.get_model_fields",
    "بولي_فاكتوري_فاكتوريس_داتاكلاس_فاكتوري_داتاكلاس_فاكتوري_يس_سوبورتيد_نوع": "polyfactory.factories.dataclass_factory.DataclassFactory.is_supported_type",
    "بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا": "polyfactory.field_meta.FieldMeta",
    "بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا_بارس_كونسترينتس": "polyfactory.field_meta.FieldMeta.parse_constraints",
    "بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا_بارس_يكسامبليس": "polyfactory.field_meta.FieldMeta.parse_examples",
    "بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا_جلب_كونسترينتس_ميتاداتا": "polyfactory.field_meta.FieldMeta.get_constraints_metadata",
    "بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا_فروم_نوع": "polyfactory.field_meta.FieldMeta.from_type",
    "بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا_نوع_ارجس": "polyfactory.field_meta.FieldMeta.type_args",
    "بولي_فاكتوري_فيلد_ميتا_كونسترينتس": "polyfactory.field_meta.Constraints",
    "بولي_فاكتوري_فيلد_ميتا_نول": "polyfactory.field_meta.Null",
    "بولي_فاكتوري_فيلد_ميتا_ورل_كونسترينتس": "polyfactory.field_meta.UrlConstraints",
    "بولي_فاكتوري_فيلدس_بوست_جينيراتيد": "polyfactory.fields.PostGenerated",
    "بولي_فاكتوري_فيلدس_بوست_جينيراتيد_إلى_قيمة": "polyfactory.fields.PostGenerated.to_value",
    "بولي_فاكتوري_فيلدس_ريكوير": "polyfactory.fields.Require",
    "بولي_فاكتوري_فيلدس_ورابيد_كالابل": "polyfactory.fields.WrappedCallable",
    "بولي_فاكتوري_فيلدس_وس": "polyfactory.fields.Use",
    "بولي_فاكتوري_فيلدس_وس_إلى_قيمة": "polyfactory.fields.Use.to_value",
    "بولي_فاكتوري_فيلدس_يجنور": "polyfactory.fields.Ignore",
    "بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_بايتات": "polyfactory.value_generators.primitives.create_random_bytes",
    "بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_بولين": "polyfactory.value_generators.primitives.create_random_boolean",
    "بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_ديسيمال": "polyfactory.value_generators.primitives.create_random_decimal",
    "بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_عشري": "polyfactory.value_generators.primitives.create_random_float",
    "بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_نص": "polyfactory.value_generators.primitives.create_random_string",
    "بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_ينتيجير": "polyfactory.value_generators.primitives.create_random_integer",
    "بولي_فاكتوري_قيمة_جينيراتورس_ريجيكس_ريجيكس_فاكتوري": "polyfactory.value_generators.regex.RegexFactory",
    "بولي_فاكتوري_قيمة_جينيراتورس_كومبليكس_أنواع_هاندل_كوليكتيون_نوع": "polyfactory.value_generators.complex_types.handle_collection_type",
    "بولي_فاكتوري_قيمة_جينيراتورس_كومبليكس_أنواع_هاندل_كوليكتيون_نوع_كوفيراج": "polyfactory.value_generators.complex_types.handle_collection_type_coverage",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_الموست_يكوال_فلوتس": "polyfactory.value_generators.constrained_numbers.almost_equal_floats",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_باسيس_بيدانتيك_مولتيبل_فاليداتور": "polyfactory.value_generators.constrained_numbers.passes_pydantic_multiple_validator",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_جلب_قيمة_ور_لاشيء": "polyfactory.value_generators.constrained_numbers.get_value_or_none",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_جلب_كونسترينيد_رقم_مدى": "polyfactory.value_generators.constrained_numbers.get_constrained_number_range",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_جلب_ينكريمينت": "polyfactory.value_generators.constrained_numbers.get_increment",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_جينيرات_كونسترينيد_رقم": "polyfactory.value_generators.constrained_numbers.generate_constrained_number",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_رقم_جينيراتور_بروتوكول": "polyfactory.value_generators.constrained_numbers.NumberGeneratorProtocol",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_فاليدات_أقصى_ديجيتس": "polyfactory.value_generators.constrained_numbers.validate_max_digits",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_هاندل_ديسيمال_طول": "polyfactory.value_generators.constrained_numbers.handle_decimal_length",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_هاندل_كونسترينيد_ديسيمال": "polyfactory.value_generators.constrained_numbers.handle_constrained_decimal",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_هاندل_كونسترينيد_صحيح": "polyfactory.value_generators.constrained_numbers.handle_constrained_int",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_هاندل_كونسترينيد_عشري": "polyfactory.value_generators.constrained_numbers.handle_constrained_float",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_يس_مولتيبلي_من_مولتيبل_من_ين_مدى": "polyfactory.value_generators.constrained_numbers.is_multiply_of_multiple_of_in_range",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_داتيس_هاندل_كونسترينيد_تاريخ": "polyfactory.value_generators.constrained_dates.handle_constrained_date",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_سترينجس_هاندل_كونسترينيد_نص_ور_بايتات": "polyfactory.value_generators.constrained_strings.handle_constrained_string_or_bytes",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_كوليكتيونس_هاندل_كونسترينيد_كوليكتيون": "polyfactory.value_generators.constrained_collections.handle_constrained_collection",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_كوليكتيونس_هاندل_كونسترينيد_مابينج": "polyfactory.value_generators.constrained_collections.handle_constrained_mapping",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_مسار_هاندل_كونسترينيد_مسار": "polyfactory.value_generators.constrained_path.handle_constrained_path",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ورل_هاندل_كونسترينيد_ورل": "polyfactory.value_generators.constrained_url.handle_constrained_url",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ويد_هاندل_كونسترينيد_ويد": "polyfactory.value_generators.constrained_uuid.handle_constrained_uuid",
    "بولي_فاكتوري_وتيلس_أنواع_فروزينديكت": "polyfactory.utils.types.Frozendict",
    "بولي_فاكتوري_وتيلس_أنواع_فروزينديكت_امسح": "polyfactory.utils.types.Frozendict.clear",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_جلب_نوع_وريجين": "polyfactory.utils.predicates.get_type_origin",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_أي": "polyfactory.utils.predicates.is_any",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_أي_انوتاتيد": "polyfactory.utils.predicates.is_any_annotated",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_اتحاد": "polyfactory.utils.predicates.is_union",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_انوتاتيد": "polyfactory.utils.predicates.is_annotated",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_جديد_نوع": "polyfactory.utils.predicates.is_new_type",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_جينيريك_الياس": "polyfactory.utils.predicates.is_generic_alias",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_ساف_سوبكلاس": "polyfactory.utils.predicates.is_safe_subclass",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_فوروارد_ريف": "polyfactory.utils.predicates.is_forward_ref",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_قاموس_مفتاح_ور_قيمة_نوع": "polyfactory.utils.predicates.is_dict_key_or_value_type",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_ليتيرال": "polyfactory.utils.predicates.is_literal",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_نوع_الياس": "polyfactory.utils.predicates.is_type_alias",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_نوع_فار": "polyfactory.utils.predicates.is_type_var",
    "بولي_فاكتوري_وتيلس_بريديكاتيس_يس_وبتيونال": "polyfactory.utils.predicates.is_optional",
    "بولي_فاكتوري_وتيلس_ديبريكاتيون_تشيك_فور_ديبريكاتيد_باراميتيرس": "polyfactory.utils.deprecation.check_for_deprecated_parameters",
    "بولي_فاكتوري_وتيلس_ديبريكاتيون_ديبريكاتيد": "polyfactory.utils.deprecation.deprecated",
    "بولي_فاكتوري_وتيلس_ديبريكاتيون_وارن_ديبريكاتيون": "polyfactory.utils.deprecation.warn_deprecation",
    "بولي_فاكتوري_وتيلس_موديل_كوفيراج_ريسولف_كوارجس_كوفيراج": "polyfactory.utils.model_coverage.resolve_kwargs_coverage",
    "بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير": "polyfactory.utils.model_coverage.CoverageContainer",
    "بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_أساس": "polyfactory.utils.model_coverage.CoverageContainerBase",
    "بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_أساس_التالي_قيمة": "polyfactory.utils.model_coverage.CoverageContainerBase.next_value",
    "بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_أساس_يس_دون": "polyfactory.utils.model_coverage.CoverageContainerBase.is_done",
    "بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_التالي_قيمة": "polyfactory.utils.model_coverage.CoverageContainer.next_value",
    "بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_كالابل": "polyfactory.utils.model_coverage.CoverageContainerCallable",
    "بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_كالابل_التالي_قيمة": "polyfactory.utils.model_coverage.CoverageContainerCallable.next_value",
    "بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_كالابل_يس_دون": "polyfactory.utils.model_coverage.CoverageContainerCallable.is_done",
    "بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_يس_دون": "polyfactory.utils.model_coverage.CoverageContainer.is_done",
    "بولي_فاكتوري_وتيلس_نورماليز_نوع_نورماليز_نوع": "polyfactory.utils.normalize_type.normalize_type",
    "بولي_فاكتوري_وتيلس_هيلبيرس_جلب_انوتاتيون_ميتاداتا": "polyfactory.utils.helpers.get_annotation_metadata",
    "بولي_فاكتوري_وتيلس_هيلبيرس_جلب_كوليكتيون_نوع": "polyfactory.utils.helpers.get_collection_type",
    "بولي_فاكتوري_وتيلس_هيلبيرس_سطّح_انوتاتيون": "polyfactory.utils.helpers.flatten_annotation",
    "بولي_فاكتوري_وتيلس_هيلبيرس_نورماليز_انوتاتيون": "polyfactory.utils.helpers.normalize_annotation",
    "بولي_فاكتوري_وتيلس_هيلبيرس_ونوراب_ارجس": "polyfactory.utils.helpers.unwrap_args",
    "بولي_فاكتوري_وتيلس_هيلبيرس_ونوراب_انوتاتيد": "polyfactory.utils.helpers.unwrap_annotated",
    "بولي_فاكتوري_وتيلس_هيلبيرس_ونوراب_انوتاتيون": "polyfactory.utils.helpers.unwrap_annotation",
    "بولي_فاكتوري_وتيلس_هيلبيرس_ونوراب_جديد_نوع": "polyfactory.utils.helpers.unwrap_new_type",
    "بولي_فاكتوري_وتيلس_هيلبيرس_ونوراب_وبتيونال": "polyfactory.utils.helpers.unwrap_optional",
    "بولي_فاكتوري_وتيلس_هيلبيرس_يس_داتاكلاس_ينستانك": "polyfactory.utils.helpers.is_dataclass_instance",
    "بولي_فاكتوري_يكسيبتيونس_باراميتير_استثناء": "polyfactory.exceptions.ParameterException",
    "بولي_فاكتوري_يكسيبتيونس_فاكتوري_استثناء": "polyfactory.exceptions.FactoryException",
    "بولي_فاكتوري_يكسيبتيونس_كونفيجوراتيون_استثناء": "polyfactory.exceptions.ConfigurationException",
    "بولي_فاكتوري_يكسيبتيونس_ميسينج_بويلد_كوارج_استثناء": "polyfactory.exceptions.MissingBuildKwargException",
    "بولي_فاكتوري_يكسيبتيونس_ميسينج_ديبيندينسي_استثناء": "polyfactory.exceptions.MissingDependencyException",
}

POLYFACTORY_CONSTS = {
    "بولي_فاكتوري_فاكتوريس_أساس_MAX_كوليكتيون_طول": "polyfactory.factories.base.MAX_COLLECTION_LENGTH",
    "بولي_فاكتوري_فاكتوريس_أساس_MIN_كوليكتيون_طول": "polyfactory.factories.base.MIN_COLLECTION_LENGTH",
    "بولي_فاكتوري_فاكتوريس_أساس_TYPE_تشيكينج": "polyfactory.factories.base.TYPE_CHECKING",
    "بولي_فاكتوري_فاكتوريس_أساس_راندوميز_كوليكتيون_طول": "polyfactory.factories.base.RANDOMIZE_COLLECTION_LENGTH",
    "بولي_فاكتوري_فاكتوريس_اترس_فاكتوري_TYPE_تشيكينج": "polyfactory.factories.attrs_factory.TYPE_CHECKING",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_TYPE_تشيكينج": "polyfactory.factories.pydantic_factory.TYPE_CHECKING",
    "بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_فيرسيون": "polyfactory.factories.pydantic_factory.VERSION",
    "بولي_فاكتوري_فيلد_ميتا_TYPE_تشيكينج": "polyfactory.field_meta.TYPE_CHECKING",
    "بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_TYPE_تشيكينج": "polyfactory.value_generators.primitives.TYPE_CHECKING",
    "بولي_فاكتوري_قيمة_جينيراتورس_ريجيكس_TYPE_تشيكينج": "polyfactory.value_generators.regex.TYPE_CHECKING",
    "بولي_فاكتوري_قيمة_جينيراتورس_كومبليكس_أنواع_TYPE_تشيكينج": "polyfactory.value_generators.complex_types.TYPE_CHECKING",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_ROUND_DOWN": "polyfactory.value_generators.constrained_numbers.ROUND_DOWN",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_TYPE_تشيكينج": "polyfactory.value_generators.constrained_numbers.TYPE_CHECKING",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_داتيس_TYPE_تشيكينج": "polyfactory.value_generators.constrained_dates.TYPE_CHECKING",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_سترينجس_TYPE_تشيكينج": "polyfactory.value_generators.constrained_strings.TYPE_CHECKING",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_كوليكتيونس_TYPE_تشيكينج": "polyfactory.value_generators.constrained_collections.TYPE_CHECKING",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ويد_UUID_فيرسيون_1": "polyfactory.value_generators.constrained_uuid.UUID_VERSION_1",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ويد_UUID_فيرسيون_3": "polyfactory.value_generators.constrained_uuid.UUID_VERSION_3",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ويد_UUID_فيرسيون_4": "polyfactory.value_generators.constrained_uuid.UUID_VERSION_4",
    "بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ويد_UUID_فيرسيون_5": "polyfactory.value_generators.constrained_uuid.UUID_VERSION_5",
    "بولي_فاكتوري_كونستانتس_MAX_كوليكتيون_طول": "polyfactory.constants.MAX_COLLECTION_LENGTH",
    "بولي_فاكتوري_كونستانتس_MIN_كوليكتيون_طول": "polyfactory.constants.MIN_COLLECTION_LENGTH",
    "بولي_فاكتوري_كونستانتس_راندوميز_كوليكتيون_طول": "polyfactory.constants.RANDOMIZE_COLLECTION_LENGTH",
    "بولي_فاكتوري_وتيلس_أنواع_TYPE_تشيكينج": "polyfactory.utils.types.TYPE_CHECKING",
    "بولي_فاكتوري_وتيلس_نورماليز_نوع_TYPE_تشيكينج": "polyfactory.utils.normalize_type.TYPE_CHECKING",
}

IMPORT_MODULES = ['polyfactory', 'polyfactory.constants', 'polyfactory.decorators', 'polyfactory.exceptions', 'polyfactory.factories.attrs_factory', 'polyfactory.factories.base', 'polyfactory.factories.dataclass_factory', 'polyfactory.factories.pydantic_factory', 'polyfactory.factories.typed_dict_factory', 'polyfactory.field_meta', 'polyfactory.fields', 'polyfactory.persistence', 'polyfactory.pytest_plugin', 'polyfactory.utils.deprecation', 'polyfactory.utils.helpers', 'polyfactory.utils.model_coverage', 'polyfactory.utils.normalize_type', 'polyfactory.utils.predicates', 'polyfactory.utils.types', 'polyfactory.value_generators.complex_types', 'polyfactory.value_generators.constrained_collections', 'polyfactory.value_generators.constrained_dates', 'polyfactory.value_generators.constrained_numbers', 'polyfactory.value_generators.constrained_path', 'polyfactory.value_generators.constrained_strings', 'polyfactory.value_generators.constrained_url', 'polyfactory.value_generators.constrained_uuid', 'polyfactory.value_generators.primitives', 'polyfactory.value_generators.regex']
IMPORT_CHECK = r"(?<![\w.])(?:polyfactory)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POLYFACTORY_HELP = [
    "# polyfactory - مصانع بيانات الاختبار",
]

_POLYFACTORY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _polyfactory_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POLYFACTORY_CONSTS:
        return POLYFACTORY_CONSTS[word]
    if word in POLYFACTORY_FUNCS:
        return POLYFACTORY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POLYFACTORY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POLYFACTORY_TOKEN.sub(_polyfactory_replace, text)
