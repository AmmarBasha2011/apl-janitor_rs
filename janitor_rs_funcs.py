"""مولّد تلقائياً — مكتبة janitor_rs لـ APL.

مكتبة janitor_rs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية janitor_rs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JANITOR_RS_FUNCS = {
    "جانيتور_رس_جانيتور_رس_دوال_ريجيونس_اجريجات": "janitor_rs.janitor_rs.dual_regions_aggregate",
    "جانيتور_رس_جانيتور_رس_دوال_ريجيونس_اجريجات_اعكس": "janitor_rs.janitor_rs.dual_regions_aggregate_reverse",
    "جانيتور_رس_جانيتور_رس_دوال_ريجيونس_اند_ريسيدوال_اجريجات": "janitor_rs.janitor_rs.dual_regions_and_residual_aggregate",
    "جانيتور_رس_جانيتور_رس_دوال_ريجيونس_اند_ريسيدوال_اجريجات_اعكس": "janitor_rs.janitor_rs.dual_regions_and_residual_aggregate_reverse",
    "جانيتور_رس_جانيتور_رس_دوال_ريجيونس_اند_ريسيدوال_ينديسيس": "janitor_rs.janitor_rs.dual_regions_and_residual_indices",
    "جانيتور_رس_جانيتور_رس_دوال_ريجيونس_ينديسيس": "janitor_rs.janitor_rs.dual_regions_indices",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_يكستينديد_ينديسيس_صحيح_16": "janitor_rs.janitor_rs.single_join_extended_indices_int16",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_يكستينديد_ينديسيس_صحيح_32": "janitor_rs.janitor_rs.single_join_extended_indices_int32",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_يكستينديد_ينديسيس_صحيح_64": "janitor_rs.janitor_rs.single_join_extended_indices_int64",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_يكستينديد_ينديسيس_صحيح_8": "janitor_rs.janitor_rs.single_join_extended_indices_int8",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_يكستينديد_ينديسيس_ف_32": "janitor_rs.janitor_rs.single_join_extended_indices_f32",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_يكستينديد_ينديسيس_ف_64": "janitor_rs.janitor_rs.single_join_extended_indices_f64",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_يكستينديد_ينديسيس_وينت_16": "janitor_rs.janitor_rs.single_join_extended_indices_uint16",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_يكستينديد_ينديسيس_وينت_32": "janitor_rs.janitor_rs.single_join_extended_indices_uint32",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_يكستينديد_ينديسيس_وينت_64": "janitor_rs.janitor_rs.single_join_extended_indices_uint64",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_يكستينديد_ينديسيس_وينت_8": "janitor_rs.janitor_rs.single_join_extended_indices_uint8",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_ينديسيس_صحيح_16": "janitor_rs.janitor_rs.single_join_indices_int16",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_ينديسيس_صحيح_32": "janitor_rs.janitor_rs.single_join_indices_int32",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_ينديسيس_صحيح_64": "janitor_rs.janitor_rs.single_join_indices_int64",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_ينديسيس_صحيح_8": "janitor_rs.janitor_rs.single_join_indices_int8",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_ينديسيس_ف_32": "janitor_rs.janitor_rs.single_join_indices_f32",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_ينديسيس_ف_64": "janitor_rs.janitor_rs.single_join_indices_f64",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_ينديسيس_وينت_16": "janitor_rs.janitor_rs.single_join_indices_uint16",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_ينديسيس_وينت_32": "janitor_rs.janitor_rs.single_join_indices_uint32",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_ينديسيس_وينت_64": "janitor_rs.janitor_rs.single_join_indices_uint64",
    "جانيتور_رس_جانيتور_رس_سينجل_اربط_ينديسيس_وينت_8": "janitor_rs.janitor_rs.single_join_indices_uint8",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_اعكس_صحيح_16": "janitor_rs.janitor_rs.single_range_aggregate_reverse_int16",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_اعكس_صحيح_32": "janitor_rs.janitor_rs.single_range_aggregate_reverse_int32",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_اعكس_صحيح_64": "janitor_rs.janitor_rs.single_range_aggregate_reverse_int64",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_اعكس_صحيح_8": "janitor_rs.janitor_rs.single_range_aggregate_reverse_int8",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_اعكس_ف_32": "janitor_rs.janitor_rs.single_range_aggregate_reverse_f32",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_اعكس_ف_64": "janitor_rs.janitor_rs.single_range_aggregate_reverse_f64",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_اعكس_وينت_16": "janitor_rs.janitor_rs.single_range_aggregate_reverse_uint16",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_اعكس_وينت_32": "janitor_rs.janitor_rs.single_range_aggregate_reverse_uint32",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_اعكس_وينت_64": "janitor_rs.janitor_rs.single_range_aggregate_reverse_uint64",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_اعكس_وينت_8": "janitor_rs.janitor_rs.single_range_aggregate_reverse_uint8",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_صحيح_16": "janitor_rs.janitor_rs.single_range_aggregate_int16",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_صحيح_32": "janitor_rs.janitor_rs.single_range_aggregate_int32",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_صحيح_64": "janitor_rs.janitor_rs.single_range_aggregate_int64",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_صحيح_8": "janitor_rs.janitor_rs.single_range_aggregate_int8",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_ف_32": "janitor_rs.janitor_rs.single_range_aggregate_f32",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_ف_64": "janitor_rs.janitor_rs.single_range_aggregate_f64",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_وينت_16": "janitor_rs.janitor_rs.single_range_aggregate_uint16",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_وينت_32": "janitor_rs.janitor_rs.single_range_aggregate_uint32",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_وينت_64": "janitor_rs.janitor_rs.single_range_aggregate_uint64",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_اجريجات_وينت_8": "janitor_rs.janitor_rs.single_range_aggregate_uint8",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_محمول_ينديسيس_صحيح_16": "janitor_rs.janitor_rs.single_range_predicate_indices_int16",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_محمول_ينديسيس_صحيح_32": "janitor_rs.janitor_rs.single_range_predicate_indices_int32",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_محمول_ينديسيس_صحيح_64": "janitor_rs.janitor_rs.single_range_predicate_indices_int64",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_محمول_ينديسيس_صحيح_8": "janitor_rs.janitor_rs.single_range_predicate_indices_int8",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_محمول_ينديسيس_ف_32": "janitor_rs.janitor_rs.single_range_predicate_indices_f32",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_محمول_ينديسيس_ف_64": "janitor_rs.janitor_rs.single_range_predicate_indices_f64",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_محمول_ينديسيس_وينت_16": "janitor_rs.janitor_rs.single_range_predicate_indices_uint16",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_محمول_ينديسيس_وينت_32": "janitor_rs.janitor_rs.single_range_predicate_indices_uint32",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_محمول_ينديسيس_وينت_64": "janitor_rs.janitor_rs.single_range_predicate_indices_uint64",
    "جانيتور_رس_جانيتور_رس_سينجل_مدى_محمول_ينديسيس_وينت_8": "janitor_rs.janitor_rs.single_range_predicate_indices_uint8",
    "جانيتور_رس_جانيتور_رس_مدى_اربط_اجريجات": "janitor_rs.janitor_rs.range_join_aggregate",
    "جانيتور_رس_جانيتور_رس_مدى_اربط_اجريجات_اعكس": "janitor_rs.janitor_rs.range_join_aggregate_reverse",
    "جانيتور_رس_جانيتور_رس_مدى_اربط_يكستينديد_اجريجات": "janitor_rs.janitor_rs.range_join_extended_aggregate",
    "جانيتور_رس_جانيتور_رس_مدى_اربط_يكستينديد_اجريجات_اعكس": "janitor_rs.janitor_rs.range_join_extended_aggregate_reverse",
    "جانيتور_رس_جانيتور_رس_مدى_اربط_يكستينديد_ينديسيس": "janitor_rs.janitor_rs.range_join_extended_indices",
    "جانيتور_رس_جانيتور_رس_مدى_اربط_ينديسيس": "janitor_rs.janitor_rs.range_join_indices",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_اجريجات": "janitor_rs.janitor_rs.range_anchor_extended_aggregate",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_اجريجات_اعكس": "janitor_rs.janitor_rs.range_anchor_extended_aggregate_reverse",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_ينديسيس_صحيح_16": "janitor_rs.janitor_rs.range_anchor_extended_indices_int16",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_ينديسيس_صحيح_32": "janitor_rs.janitor_rs.range_anchor_extended_indices_int32",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_ينديسيس_صحيح_64": "janitor_rs.janitor_rs.range_anchor_extended_indices_int64",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_ينديسيس_صحيح_8": "janitor_rs.janitor_rs.range_anchor_extended_indices_int8",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_ينديسيس_ف_32": "janitor_rs.janitor_rs.range_anchor_extended_indices_f32",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_ينديسيس_ف_64": "janitor_rs.janitor_rs.range_anchor_extended_indices_f64",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_ينديسيس_وينت_16": "janitor_rs.janitor_rs.range_anchor_extended_indices_uint16",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_ينديسيس_وينت_32": "janitor_rs.janitor_rs.range_anchor_extended_indices_uint32",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_ينديسيس_وينت_64": "janitor_rs.janitor_rs.range_anchor_extended_indices_uint64",
    "جانيتور_رس_جانيتور_رس_مدى_انتشور_يكستينديد_ينديسيس_وينت_8": "janitor_rs.janitor_rs.range_anchor_extended_indices_uint8",
    "جانيتور_رس_جانيتور_رس_مدى_يكسيستس_ينديسيس": "janitor_rs.janitor_rs.range_exists_indices",
    "جانيتور_رس_جانيتور_رس_ن_ريجيون_اجريجات": "janitor_rs.janitor_rs.n_region_aggregate",
    "جانيتور_رس_جانيتور_رس_ن_ريجيون_اجريجات_اعكس": "janitor_rs.janitor_rs.n_region_aggregate_reverse",
    "جانيتور_رس_جانيتور_رس_ن_ريجيون_اند_ريسيدوال_اجريجات": "janitor_rs.janitor_rs.n_region_and_residual_aggregate",
    "جانيتور_رس_جانيتور_رس_ن_ريجيون_اند_ريسيدوال_اجريجات_اعكس": "janitor_rs.janitor_rs.n_region_and_residual_aggregate_reverse",
    "جانيتور_رس_جانيتور_رس_ن_ريجيون_اند_ريسيدوال_ينديسيس": "janitor_rs.janitor_rs.n_region_and_residual_indices",
    "جانيتور_رس_جانيتور_رس_ن_ريجيون_ينديسيس": "janitor_rs.janitor_rs.n_region_indices",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_اعكس_صحيح_16": "janitor_rs.janitor_rs.not_equals_aggregate_reverse_int16",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_اعكس_صحيح_32": "janitor_rs.janitor_rs.not_equals_aggregate_reverse_int32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_اعكس_صحيح_64": "janitor_rs.janitor_rs.not_equals_aggregate_reverse_int64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_اعكس_صحيح_8": "janitor_rs.janitor_rs.not_equals_aggregate_reverse_int8",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_اعكس_ف_32": "janitor_rs.janitor_rs.not_equals_aggregate_reverse_f32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_اعكس_ف_64": "janitor_rs.janitor_rs.not_equals_aggregate_reverse_f64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_اعكس_وينت_16": "janitor_rs.janitor_rs.not_equals_aggregate_reverse_uint16",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_اعكس_وينت_32": "janitor_rs.janitor_rs.not_equals_aggregate_reverse_uint32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_اعكس_وينت_64": "janitor_rs.janitor_rs.not_equals_aggregate_reverse_uint64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_اعكس_وينت_8": "janitor_rs.janitor_rs.not_equals_aggregate_reverse_uint8",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_صحيح_16": "janitor_rs.janitor_rs.not_equals_aggregate_int16",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_صحيح_32": "janitor_rs.janitor_rs.not_equals_aggregate_int32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_صحيح_64": "janitor_rs.janitor_rs.not_equals_aggregate_int64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_صحيح_8": "janitor_rs.janitor_rs.not_equals_aggregate_int8",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_ف_32": "janitor_rs.janitor_rs.not_equals_aggregate_f32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_ف_64": "janitor_rs.janitor_rs.not_equals_aggregate_f64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_وينت_16": "janitor_rs.janitor_rs.not_equals_aggregate_uint16",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_وينت_32": "janitor_rs.janitor_rs.not_equals_aggregate_uint32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_وينت_64": "janitor_rs.janitor_rs.not_equals_aggregate_uint64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_اجريجات_وينت_8": "janitor_rs.janitor_rs.not_equals_aggregate_uint8",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_اعكس_صحيح_16": "janitor_rs.janitor_rs.not_equals_extended_aggregate_reverse_int16",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_اعكس_صحيح_32": "janitor_rs.janitor_rs.not_equals_extended_aggregate_reverse_int32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_اعكس_صحيح_64": "janitor_rs.janitor_rs.not_equals_extended_aggregate_reverse_int64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_اعكس_صحيح_8": "janitor_rs.janitor_rs.not_equals_extended_aggregate_reverse_int8",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_اعكس_ف_32": "janitor_rs.janitor_rs.not_equals_extended_aggregate_reverse_f32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_اعكس_ف_64": "janitor_rs.janitor_rs.not_equals_extended_aggregate_reverse_f64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_اعكس_وينت_16": "janitor_rs.janitor_rs.not_equals_extended_aggregate_reverse_uint16",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_اعكس_وينت_32": "janitor_rs.janitor_rs.not_equals_extended_aggregate_reverse_uint32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_اعكس_وينت_64": "janitor_rs.janitor_rs.not_equals_extended_aggregate_reverse_uint64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_اعكس_وينت_8": "janitor_rs.janitor_rs.not_equals_extended_aggregate_reverse_uint8",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_صحيح_16": "janitor_rs.janitor_rs.not_equals_extended_aggregate_int16",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_صحيح_32": "janitor_rs.janitor_rs.not_equals_extended_aggregate_int32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_صحيح_64": "janitor_rs.janitor_rs.not_equals_extended_aggregate_int64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_صحيح_8": "janitor_rs.janitor_rs.not_equals_extended_aggregate_int8",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_ف_32": "janitor_rs.janitor_rs.not_equals_extended_aggregate_f32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_ف_64": "janitor_rs.janitor_rs.not_equals_extended_aggregate_f64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_وينت_16": "janitor_rs.janitor_rs.not_equals_extended_aggregate_uint16",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_وينت_32": "janitor_rs.janitor_rs.not_equals_extended_aggregate_uint32",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_وينت_64": "janitor_rs.janitor_rs.not_equals_extended_aggregate_uint64",
    "جانيتور_رس_جانيتور_رس_نوت_يكوالس_يكستينديد_اجريجات_وينت_8": "janitor_rs.janitor_rs.not_equals_extended_aggregate_uint8",
    "جانيتور_رس_جانيتور_رس_يكوي_اجريجات": "janitor_rs.janitor_rs.equi_aggregate",
    "جانيتور_رس_جانيتور_رس_يكوي_فقط_ينديسيس": "janitor_rs.janitor_rs.equi_only_indices",
    "جانيتور_رس_جانيتور_رس_يكوي_مدى_اند_ريسيدوال_ينديسيس": "janitor_rs.janitor_rs.equi_range_and_residual_indices",
    "جانيتور_رس_جانيتور_رس_يكوي_مدى_ينديسيس": "janitor_rs.janitor_rs.equi_range_indices",
    "جانيتور_رس_جانيتور_رس_يكوي_ني_ينديسيس": "janitor_rs.janitor_rs.equi_ne_indices",
    "جانيتور_رس_جانيتور_رس_يكوي_ونيق_ريسيدوال_ينديسيس": "janitor_rs.janitor_rs.equi_uniq_residual_indices",
}

JANITOR_RS_CONSTS = {
}

IMPORT_MODULES = ['janitor_rs', 'janitor_rs.janitor_rs']
IMPORT_CHECK = r"(?<![\w.])(?:janitor_rs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JANITOR_RS_HELP = [
    "# janitor_rs - مكتبة janitor_rs للغة APL",
]

_JANITOR_RS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _janitor_rs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JANITOR_RS_CONSTS:
        return JANITOR_RS_CONSTS[word]
    if word in JANITOR_RS_FUNCS:
        return JANITOR_RS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JANITOR_RS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JANITOR_RS_TOKEN.sub(_janitor_rs_replace, text)
