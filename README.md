# مكتبة type_enforced للغة APL

مكتبة type_enforced للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `type_enforced`.

## التثبيت

```
عمار مكتبة تحميل type_enforced
```

أو من داخل مشروعك:

```apl
استورد type_enforced
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `type_enforced`، فلازم تكون متسطبة:

```
pip install type_enforced
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 23، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نوع_ينفورسيد_سبيسياليزيد_إنشاء_سبيسياليزيد_كلاس` | `type_enforced.specialized.create_specialized_class` | دالة |
| `نوع_ينفورسيد_سبيسياليزيد_بويلد_سبيسياليزيد_استدعاء` | `type_enforced.specialized.build_specialized_call` | دالة |
| `نوع_ينفورسيد_سبيسياليزيد_بويلد_ينلينيد_كود` | `type_enforced.specialized.build_inlined_code` | دالة |
| `نوع_ينفورسيد_سبيسياليزيد_جينيرات_نوع_تشيك_است` | `type_enforced.specialized.generate_type_check_ast` | دالة |
| `نوع_ينفورسيد_سبيسياليزيد_كان_سبيسياليز_نوع` | `type_enforced.specialized.can_specialize_type` | دالة |
| `نوع_ينفورسيد_سبيسياليزيد_هل_تيبيديكت_نوع` | `type_enforced.specialized.is_typeddict_type` | دالة |
| `نوع_ينفورسيد_سبيسياليزيد_هل_سيلف_نوع` | `type_enforced.specialized.is_self_type` | دالة |
| `نوع_ينفورسيد_سبيسياليزيد_هل_سيمبل_نوع` | `type_enforced.specialized.is_simple_type` | دالة |
| `نوع_ينفورسيد_سبيسياليزيد_هل_كالابل_نوع` | `type_enforced.specialized.is_callable_type` | دالة |
| `نوع_ينفورسيد_سبيسياليزيد_هل_ونينيتياليزيد_كلاس_نوع` | `type_enforced.specialized.is_uninitialized_class_type` | دالة |
| `نوع_ينفورسيد_كب_فاست_استدعاء` | `type_enforced.cpp.FastCall` | دالة |
| `نوع_ينفورسيد_كب_فاليداتور` | `type_enforced.cpp.Validator` | دالة |
| `نوع_ينفورسيد_كب_فاليداتور_فاليدات` | `type_enforced.cpp.Validator.validate` | دالة |
| `نوع_ينفورسيد_وتيلس_بارتيال` | `type_enforced.utils.Partial` | دالة |
| `نوع_ينفورسيد_وتيلس_جينيريك_كونسترينت` | `type_enforced.utils.GenericConstraint` | دالة |
| `نوع_ينفورسيد_وتيلس_ديب_ميرج` | `type_enforced.utils.DeepMerge` | دالة |
| `نوع_ينفورسيد_وتيلس_كب_تشيك` | `type_enforced.utils.cpp_check` | دالة |
| `نوع_ينفورسيد_وتيلس_كونسترينت` | `type_enforced.utils.Constraint` | دالة |
| `نوع_ينفورسيد_وتيلس_ميرج_نوع_ديكتس` | `type_enforced.utils.merge_type_dicts` | دالة |
| `نوع_ينفورسيد_وتيلس_ويث_سوبكلاسيس` | `type_enforced.utils.WithSubclasses` | دالة |
| `نوع_ينفورسيد_وتيلس_يملك_كب` | `type_enforced.utils.has_cpp` | دالة |
| `نوع_ينفورسيد_ينفورسير_فونكتيون_ميثود_ينفورسير` | `type_enforced.enforcer.FunctionMethodEnforcer` | دالة |
| `نوع_ينفورسيد_ينفورسير_فونكتيون_ميثود_ينفورسير_ميتا` | `type_enforced.enforcer.FunctionMethodEnforcerMeta` | دالة |
