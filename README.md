# مكتبة polyfactory للغة APL

مصانع بيانات الاختبار. كلمات عربية للغة APL تلف حزمة Python الحقيقية `polyfactory`.

## التثبيت

```
عمار مكتبة تحميل polyfactory
```

أو من داخل مشروعك:

```apl
استورد polyfactory
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `polyfactory`، فلازم تكون متسطبة:

```
pip install polyfactory
```

## الكلمات اللي بتضيفها

**178 عنصراً عربياً** (الدوال: 153، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بولي_فاكتوري_بيتيست_بلوجين_ريجيستير_فيكستور` | `polyfactory.pytest_plugin.register_fixture` | دالة |
| `بولي_فاكتوري_بيتيست_بلوجين_فاكتوري_فيكستور` | `polyfactory.pytest_plugin.FactoryFixture` | دالة |
| `بولي_فاكتوري_بيرسيستينك_اسينك_بيرسيستينك_بروتوكول` | `polyfactory.persistence.AsyncPersistenceProtocol` | دالة |
| `بولي_فاكتوري_بيرسيستينك_اسينك_بيرسيستينك_بروتوكول_ساف` | `polyfactory.persistence.AsyncPersistenceProtocol.save` | دالة |
| `بولي_فاكتوري_بيرسيستينك_اسينك_بيرسيستينك_بروتوكول_ساف_كثير` | `polyfactory.persistence.AsyncPersistenceProtocol.save_many` | دالة |
| `بولي_فاكتوري_بيرسيستينك_تزامن_بيرسيستينك_بروتوكول` | `polyfactory.persistence.SyncPersistenceProtocol` | دالة |
| `بولي_فاكتوري_بيرسيستينك_تزامن_بيرسيستينك_بروتوكول_ساف` | `polyfactory.persistence.SyncPersistenceProtocol.save` | دالة |
| `بولي_فاكتوري_بيرسيستينك_تزامن_بيرسيستينك_بروتوكول_ساف_كثير` | `polyfactory.persistence.SyncPersistenceProtocol.save_many` | دالة |
| `بولي_فاكتوري_ديكوراتورس_بوست_جينيراتيد` | `polyfactory.decorators.post_generated` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري` | `polyfactory.factories.base.BaseFactory` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_أضف_بروفيدير` | `polyfactory.factories.base.BaseFactory.add_provider` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_إنشاء_اسينك` | `polyfactory.factories.base.BaseFactory.create_async` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_إنشاء_باتش_اسينك` | `polyfactory.factories.base.BaseFactory.create_batch_async` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_إنشاء_باتش_تزامن` | `polyfactory.factories.base.BaseFactory.create_batch_sync` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_إنشاء_تزامن` | `polyfactory.factories.base.BaseFactory.create_sync` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_إنشاء_فاكتوري` | `polyfactory.factories.base.BaseFactory.create_factory` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_باتش` | `polyfactory.factories.base.BaseFactory.batch` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_بروسيس_كوارجس` | `polyfactory.factories.base.BaseFactory.process_kwargs` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_بروسيس_كوارجس_كوفيراج` | `polyfactory.factories.base.BaseFactory.process_kwargs_coverage` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_بويلد` | `polyfactory.factories.base.BaseFactory.build` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_بروفيدير_طبّق` | `polyfactory.factories.base.BaseFactory.get_provider_map` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_فاكتوري_فيلدس` | `polyfactory.factories.base.BaseFactory.get_factory_fields` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_فيلد_قيمة` | `polyfactory.factories.base.BaseFactory.get_field_value` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_فيلد_قيمة_كوفيراج` | `polyfactory.factories.base.BaseFactory.get_field_value_coverage` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_كونسترينيد_فيلد_قيمة` | `polyfactory.factories.base.BaseFactory.get_constrained_field_value` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_جلب_موديل_فيلدس` | `polyfactory.factories.base.BaseFactory.get_model_fields` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_سيد_عشوائي` | `polyfactory.factories.base.BaseFactory.seed_random` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_شاولد_ضبط_فيلد_قيمة` | `polyfactory.factories.base.BaseFactory.should_set_field_value` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_شاولد_ضبط_لاشيء_قيمة` | `polyfactory.factories.base.BaseFactory.should_set_none_value` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_شاولد_وس_افتراضي_قيمة` | `polyfactory.factories.base.BaseFactory.should_use_default_value` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_شاولد_وس_يكسامبل_قيمة` | `polyfactory.factories.base.BaseFactory.should_use_example_value` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_كوفيراج` | `polyfactory.factories.base.BaseFactory.coverage` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_يس_باتش_فاكتوري_نوع` | `polyfactory.factories.base.BaseFactory.is_batch_factory_type` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_يس_سوبورتيد_نوع` | `polyfactory.factories.base.BaseFactory.is_supported_type` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_يس_فاكتوري_نوع` | `polyfactory.factories.base.BaseFactory.is_factory_type` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_يس_يجنوريد_نوع` | `polyfactory.factories.base.BaseFactory.is_ignored_type` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_أساس_فاكتوري_يكستراكت_فيلد_بويلد_باراميتيرس` | `polyfactory.factories.base.BaseFactory.extract_field_build_parameters` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_بويلد_كونتيكست` | `polyfactory.factories.base.BuildContext` | دالة |
| `بولي_فاكتوري_فاكتوريس_اترس_فاكتوري_اترس_فاكتوري` | `polyfactory.factories.attrs_factory.AttrsFactory` | دالة |
| `بولي_فاكتوري_فاكتوريس_اترس_فاكتوري_اترس_فاكتوري_جلب_موديل_فيلدس` | `polyfactory.factories.attrs_factory.AttrsFactory.get_model_fields` | دالة |
| `بولي_فاكتوري_فاكتوريس_اترس_فاكتوري_اترس_فاكتوري_ريسولف_أنواع` | `polyfactory.factories.attrs_factory.AttrsFactory.resolve_types` | دالة |
| `بولي_فاكتوري_فاكتوريس_اترس_فاكتوري_اترس_فاكتوري_يس_سوبورتيد_نوع` | `polyfactory.factories.attrs_factory.AttrsFactory.is_supported_type` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_بويلد_كونتيكست` | `polyfactory.factories.pydantic_factory.PydanticBuildContext` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_فيلد_ميتا` | `polyfactory.factories.pydantic_factory.PydanticFieldMeta` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_فيلد_ميتا_جلب_كونسترينتس_ميتاداتا` | `polyfactory.factories.pydantic_factory.PydanticFieldMeta.get_constraints_metadata` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_فيلد_ميتا_فروم_فيلد_معلومات` | `polyfactory.factories.pydantic_factory.PydanticFieldMeta.from_field_info` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_فيلد_ميتا_فروم_موديل_فيلد` | `polyfactory.factories.pydantic_factory.PydanticFieldMeta.from_model_field` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_بيدانتيك_كونسترينتس` | `polyfactory.factories.pydantic_factory.PydanticConstraints` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري` | `polyfactory.factories.pydantic_factory.ModelFactory` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_بويلد` | `polyfactory.factories.pydantic_factory.ModelFactory.build` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_جلب_بروفيدير_طبّق` | `polyfactory.factories.pydantic_factory.ModelFactory.get_provider_map` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_جلب_كونسترينيد_فيلد_قيمة` | `polyfactory.factories.pydantic_factory.ModelFactory.get_constrained_field_value` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_جلب_موديل_فيلدس` | `polyfactory.factories.pydantic_factory.ModelFactory.get_model_fields` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_شاولد_ضبط_فيلد_قيمة` | `polyfactory.factories.pydantic_factory.ModelFactory.should_set_field_value` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_كوفيراج` | `polyfactory.factories.pydantic_factory.ModelFactory.coverage` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_يس_سوبورتيد_نوع` | `polyfactory.factories.pydantic_factory.ModelFactory.is_supported_type` | دالة |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_موديل_فاكتوري_يس_كوستوم_روت_فيلد` | `polyfactory.factories.pydantic_factory.ModelFactory.is_custom_root_field` | دالة |
| `بولي_فاكتوري_فاكتوريس_تيبيد_قاموس_فاكتوري_تيبيد_قاموس_فاكتوري` | `polyfactory.factories.typed_dict_factory.TypedDictFactory` | دالة |
| `بولي_فاكتوري_فاكتوريس_تيبيد_قاموس_فاكتوري_تيبيد_قاموس_فاكتوري_جلب_موديل_فيلدس` | `polyfactory.factories.typed_dict_factory.TypedDictFactory.get_model_fields` | دالة |
| `بولي_فاكتوري_فاكتوريس_تيبيد_قاموس_فاكتوري_تيبيد_قاموس_فاكتوري_يس_سوبورتيد_نوع` | `polyfactory.factories.typed_dict_factory.TypedDictFactory.is_supported_type` | دالة |
| `بولي_فاكتوري_فاكتوريس_داتاكلاس_فاكتوري_داتاكلاس_فاكتوري` | `polyfactory.factories.dataclass_factory.DataclassFactory` | دالة |
| `بولي_فاكتوري_فاكتوريس_داتاكلاس_فاكتوري_داتاكلاس_فاكتوري_جلب_موديل_فيلدس` | `polyfactory.factories.dataclass_factory.DataclassFactory.get_model_fields` | دالة |
| `بولي_فاكتوري_فاكتوريس_داتاكلاس_فاكتوري_داتاكلاس_فاكتوري_يس_سوبورتيد_نوع` | `polyfactory.factories.dataclass_factory.DataclassFactory.is_supported_type` | دالة |
| `بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا` | `polyfactory.field_meta.FieldMeta` | دالة |
| `بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا_بارس_كونسترينتس` | `polyfactory.field_meta.FieldMeta.parse_constraints` | دالة |
| `بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا_بارس_يكسامبليس` | `polyfactory.field_meta.FieldMeta.parse_examples` | دالة |
| `بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا_جلب_كونسترينتس_ميتاداتا` | `polyfactory.field_meta.FieldMeta.get_constraints_metadata` | دالة |
| `بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا_فروم_نوع` | `polyfactory.field_meta.FieldMeta.from_type` | دالة |
| `بولي_فاكتوري_فيلد_ميتا_فيلد_ميتا_نوع_ارجس` | `polyfactory.field_meta.FieldMeta.type_args` | دالة |
| `بولي_فاكتوري_فيلد_ميتا_كونسترينتس` | `polyfactory.field_meta.Constraints` | دالة |
| `بولي_فاكتوري_فيلد_ميتا_نول` | `polyfactory.field_meta.Null` | دالة |
| `بولي_فاكتوري_فيلد_ميتا_ورل_كونسترينتس` | `polyfactory.field_meta.UrlConstraints` | دالة |
| `بولي_فاكتوري_فيلدس_بوست_جينيراتيد` | `polyfactory.fields.PostGenerated` | دالة |
| `بولي_فاكتوري_فيلدس_بوست_جينيراتيد_إلى_قيمة` | `polyfactory.fields.PostGenerated.to_value` | دالة |
| `بولي_فاكتوري_فيلدس_ريكوير` | `polyfactory.fields.Require` | دالة |
| `بولي_فاكتوري_فيلدس_ورابيد_كالابل` | `polyfactory.fields.WrappedCallable` | دالة |
| `بولي_فاكتوري_فيلدس_وس` | `polyfactory.fields.Use` | دالة |
| `بولي_فاكتوري_فيلدس_وس_إلى_قيمة` | `polyfactory.fields.Use.to_value` | دالة |
| `بولي_فاكتوري_فيلدس_يجنور` | `polyfactory.fields.Ignore` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_بايتات` | `polyfactory.value_generators.primitives.create_random_bytes` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_بولين` | `polyfactory.value_generators.primitives.create_random_boolean` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_ديسيمال` | `polyfactory.value_generators.primitives.create_random_decimal` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_عشري` | `polyfactory.value_generators.primitives.create_random_float` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_نص` | `polyfactory.value_generators.primitives.create_random_string` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_إنشاء_عشوائي_ينتيجير` | `polyfactory.value_generators.primitives.create_random_integer` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_ريجيكس_ريجيكس_فاكتوري` | `polyfactory.value_generators.regex.RegexFactory` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كومبليكس_أنواع_هاندل_كوليكتيون_نوع` | `polyfactory.value_generators.complex_types.handle_collection_type` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كومبليكس_أنواع_هاندل_كوليكتيون_نوع_كوفيراج` | `polyfactory.value_generators.complex_types.handle_collection_type_coverage` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_الموست_يكوال_فلوتس` | `polyfactory.value_generators.constrained_numbers.almost_equal_floats` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_باسيس_بيدانتيك_مولتيبل_فاليداتور` | `polyfactory.value_generators.constrained_numbers.passes_pydantic_multiple_validator` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_جلب_قيمة_ور_لاشيء` | `polyfactory.value_generators.constrained_numbers.get_value_or_none` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_جلب_كونسترينيد_رقم_مدى` | `polyfactory.value_generators.constrained_numbers.get_constrained_number_range` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_جلب_ينكريمينت` | `polyfactory.value_generators.constrained_numbers.get_increment` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_جينيرات_كونسترينيد_رقم` | `polyfactory.value_generators.constrained_numbers.generate_constrained_number` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_رقم_جينيراتور_بروتوكول` | `polyfactory.value_generators.constrained_numbers.NumberGeneratorProtocol` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_فاليدات_أقصى_ديجيتس` | `polyfactory.value_generators.constrained_numbers.validate_max_digits` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_هاندل_ديسيمال_طول` | `polyfactory.value_generators.constrained_numbers.handle_decimal_length` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_هاندل_كونسترينيد_ديسيمال` | `polyfactory.value_generators.constrained_numbers.handle_constrained_decimal` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_هاندل_كونسترينيد_صحيح` | `polyfactory.value_generators.constrained_numbers.handle_constrained_int` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_هاندل_كونسترينيد_عشري` | `polyfactory.value_generators.constrained_numbers.handle_constrained_float` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_يس_مولتيبلي_من_مولتيبل_من_ين_مدى` | `polyfactory.value_generators.constrained_numbers.is_multiply_of_multiple_of_in_range` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_داتيس_هاندل_كونسترينيد_تاريخ` | `polyfactory.value_generators.constrained_dates.handle_constrained_date` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_سترينجس_هاندل_كونسترينيد_نص_ور_بايتات` | `polyfactory.value_generators.constrained_strings.handle_constrained_string_or_bytes` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_كوليكتيونس_هاندل_كونسترينيد_كوليكتيون` | `polyfactory.value_generators.constrained_collections.handle_constrained_collection` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_كوليكتيونس_هاندل_كونسترينيد_مابينج` | `polyfactory.value_generators.constrained_collections.handle_constrained_mapping` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_مسار_هاندل_كونسترينيد_مسار` | `polyfactory.value_generators.constrained_path.handle_constrained_path` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ورل_هاندل_كونسترينيد_ورل` | `polyfactory.value_generators.constrained_url.handle_constrained_url` | دالة |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ويد_هاندل_كونسترينيد_ويد` | `polyfactory.value_generators.constrained_uuid.handle_constrained_uuid` | دالة |
| `بولي_فاكتوري_وتيلس_أنواع_فروزينديكت` | `polyfactory.utils.types.Frozendict` | دالة |
| `بولي_فاكتوري_وتيلس_أنواع_فروزينديكت_امسح` | `polyfactory.utils.types.Frozendict.clear` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_جلب_نوع_وريجين` | `polyfactory.utils.predicates.get_type_origin` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_أي` | `polyfactory.utils.predicates.is_any` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_أي_انوتاتيد` | `polyfactory.utils.predicates.is_any_annotated` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_اتحاد` | `polyfactory.utils.predicates.is_union` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_انوتاتيد` | `polyfactory.utils.predicates.is_annotated` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_جديد_نوع` | `polyfactory.utils.predicates.is_new_type` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_جينيريك_الياس` | `polyfactory.utils.predicates.is_generic_alias` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_ساف_سوبكلاس` | `polyfactory.utils.predicates.is_safe_subclass` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_فوروارد_ريف` | `polyfactory.utils.predicates.is_forward_ref` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_قاموس_مفتاح_ور_قيمة_نوع` | `polyfactory.utils.predicates.is_dict_key_or_value_type` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_ليتيرال` | `polyfactory.utils.predicates.is_literal` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_نوع_الياس` | `polyfactory.utils.predicates.is_type_alias` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_نوع_فار` | `polyfactory.utils.predicates.is_type_var` | دالة |
| `بولي_فاكتوري_وتيلس_بريديكاتيس_يس_وبتيونال` | `polyfactory.utils.predicates.is_optional` | دالة |
| `بولي_فاكتوري_وتيلس_ديبريكاتيون_تشيك_فور_ديبريكاتيد_باراميتيرس` | `polyfactory.utils.deprecation.check_for_deprecated_parameters` | دالة |
| `بولي_فاكتوري_وتيلس_ديبريكاتيون_ديبريكاتيد` | `polyfactory.utils.deprecation.deprecated` | دالة |
| `بولي_فاكتوري_وتيلس_ديبريكاتيون_وارن_ديبريكاتيون` | `polyfactory.utils.deprecation.warn_deprecation` | دالة |
| `بولي_فاكتوري_وتيلس_موديل_كوفيراج_ريسولف_كوارجس_كوفيراج` | `polyfactory.utils.model_coverage.resolve_kwargs_coverage` | دالة |
| `بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير` | `polyfactory.utils.model_coverage.CoverageContainer` | دالة |
| `بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_أساس` | `polyfactory.utils.model_coverage.CoverageContainerBase` | دالة |
| `بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_أساس_التالي_قيمة` | `polyfactory.utils.model_coverage.CoverageContainerBase.next_value` | دالة |
| `بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_أساس_يس_دون` | `polyfactory.utils.model_coverage.CoverageContainerBase.is_done` | دالة |
| `بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_التالي_قيمة` | `polyfactory.utils.model_coverage.CoverageContainer.next_value` | دالة |
| `بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_كالابل` | `polyfactory.utils.model_coverage.CoverageContainerCallable` | دالة |
| `بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_كالابل_التالي_قيمة` | `polyfactory.utils.model_coverage.CoverageContainerCallable.next_value` | دالة |
| `بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_كالابل_يس_دون` | `polyfactory.utils.model_coverage.CoverageContainerCallable.is_done` | دالة |
| `بولي_فاكتوري_وتيلس_موديل_كوفيراج_كوفيراج_كونتينير_يس_دون` | `polyfactory.utils.model_coverage.CoverageContainer.is_done` | دالة |
| `بولي_فاكتوري_وتيلس_نورماليز_نوع_نورماليز_نوع` | `polyfactory.utils.normalize_type.normalize_type` | دالة |
| `بولي_فاكتوري_وتيلس_هيلبيرس_جلب_انوتاتيون_ميتاداتا` | `polyfactory.utils.helpers.get_annotation_metadata` | دالة |
| `بولي_فاكتوري_وتيلس_هيلبيرس_جلب_كوليكتيون_نوع` | `polyfactory.utils.helpers.get_collection_type` | دالة |
| `بولي_فاكتوري_وتيلس_هيلبيرس_سطّح_انوتاتيون` | `polyfactory.utils.helpers.flatten_annotation` | دالة |
| `بولي_فاكتوري_وتيلس_هيلبيرس_نورماليز_انوتاتيون` | `polyfactory.utils.helpers.normalize_annotation` | دالة |
| `بولي_فاكتوري_وتيلس_هيلبيرس_ونوراب_ارجس` | `polyfactory.utils.helpers.unwrap_args` | دالة |
| `بولي_فاكتوري_وتيلس_هيلبيرس_ونوراب_انوتاتيد` | `polyfactory.utils.helpers.unwrap_annotated` | دالة |
| `بولي_فاكتوري_وتيلس_هيلبيرس_ونوراب_انوتاتيون` | `polyfactory.utils.helpers.unwrap_annotation` | دالة |
| `بولي_فاكتوري_وتيلس_هيلبيرس_ونوراب_جديد_نوع` | `polyfactory.utils.helpers.unwrap_new_type` | دالة |
| `بولي_فاكتوري_وتيلس_هيلبيرس_ونوراب_وبتيونال` | `polyfactory.utils.helpers.unwrap_optional` | دالة |
| `بولي_فاكتوري_وتيلس_هيلبيرس_يس_داتاكلاس_ينستانك` | `polyfactory.utils.helpers.is_dataclass_instance` | دالة |
| `بولي_فاكتوري_يكسيبتيونس_باراميتير_استثناء` | `polyfactory.exceptions.ParameterException` | دالة |
| `بولي_فاكتوري_يكسيبتيونس_فاكتوري_استثناء` | `polyfactory.exceptions.FactoryException` | دالة |
| `بولي_فاكتوري_يكسيبتيونس_كونفيجوراتيون_استثناء` | `polyfactory.exceptions.ConfigurationException` | دالة |
| `بولي_فاكتوري_يكسيبتيونس_ميسينج_بويلد_كوارج_استثناء` | `polyfactory.exceptions.MissingBuildKwargException` | دالة |
| `بولي_فاكتوري_يكسيبتيونس_ميسينج_ديبيندينسي_استثناء` | `polyfactory.exceptions.MissingDependencyException` | دالة |
| `بولي_فاكتوري_فاكتوريس_أساس_MAX_كوليكتيون_طول` | `polyfactory.factories.base.MAX_COLLECTION_LENGTH` | ثابت |
| `بولي_فاكتوري_فاكتوريس_أساس_MIN_كوليكتيون_طول` | `polyfactory.factories.base.MIN_COLLECTION_LENGTH` | ثابت |
| `بولي_فاكتوري_فاكتوريس_أساس_TYPE_تشيكينج` | `polyfactory.factories.base.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_فاكتوريس_أساس_راندوميز_كوليكتيون_طول` | `polyfactory.factories.base.RANDOMIZE_COLLECTION_LENGTH` | ثابت |
| `بولي_فاكتوري_فاكتوريس_اترس_فاكتوري_TYPE_تشيكينج` | `polyfactory.factories.attrs_factory.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_TYPE_تشيكينج` | `polyfactory.factories.pydantic_factory.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_فاكتوريس_بيدانتيك_فاكتوري_فيرسيون` | `polyfactory.factories.pydantic_factory.VERSION` | ثابت |
| `بولي_فاكتوري_فيلد_ميتا_TYPE_تشيكينج` | `polyfactory.field_meta.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_بريميتيفيس_TYPE_تشيكينج` | `polyfactory.value_generators.primitives.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_ريجيكس_TYPE_تشيكينج` | `polyfactory.value_generators.regex.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_كومبليكس_أنواع_TYPE_تشيكينج` | `polyfactory.value_generators.complex_types.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_ROUND_DOWN` | `polyfactory.value_generators.constrained_numbers.ROUND_DOWN` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_أرقام_TYPE_تشيكينج` | `polyfactory.value_generators.constrained_numbers.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_داتيس_TYPE_تشيكينج` | `polyfactory.value_generators.constrained_dates.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_سترينجس_TYPE_تشيكينج` | `polyfactory.value_generators.constrained_strings.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_كوليكتيونس_TYPE_تشيكينج` | `polyfactory.value_generators.constrained_collections.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ويد_UUID_فيرسيون_1` | `polyfactory.value_generators.constrained_uuid.UUID_VERSION_1` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ويد_UUID_فيرسيون_3` | `polyfactory.value_generators.constrained_uuid.UUID_VERSION_3` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ويد_UUID_فيرسيون_4` | `polyfactory.value_generators.constrained_uuid.UUID_VERSION_4` | ثابت |
| `بولي_فاكتوري_قيمة_جينيراتورس_كونسترينيد_ويد_UUID_فيرسيون_5` | `polyfactory.value_generators.constrained_uuid.UUID_VERSION_5` | ثابت |
| `بولي_فاكتوري_كونستانتس_MAX_كوليكتيون_طول` | `polyfactory.constants.MAX_COLLECTION_LENGTH` | ثابت |
| `بولي_فاكتوري_كونستانتس_MIN_كوليكتيون_طول` | `polyfactory.constants.MIN_COLLECTION_LENGTH` | ثابت |
| `بولي_فاكتوري_كونستانتس_راندوميز_كوليكتيون_طول` | `polyfactory.constants.RANDOMIZE_COLLECTION_LENGTH` | ثابت |
| `بولي_فاكتوري_وتيلس_أنواع_TYPE_تشيكينج` | `polyfactory.utils.types.TYPE_CHECKING` | ثابت |
| `بولي_فاكتوري_وتيلس_نورماليز_نوع_TYPE_تشيكينج` | `polyfactory.utils.normalize_type.TYPE_CHECKING` | ثابت |
