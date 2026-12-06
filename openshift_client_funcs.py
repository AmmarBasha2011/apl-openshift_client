"""مولّد تلقائياً — مكتبة openshift_client لـ APL.

مكتبة openshift_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openshift_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENSHIFT_CLIENT_FUNCS = {
    "وبينشيفت_كلينت_أساس_فيربس_إنشاء": "openshift_client.base_verbs.create",
    "وبينشيفت_كلينت_أساس_فيربس_ابلي": "openshift_client.base_verbs.apply",
    "وبينشيفت_كلينت_أساس_فيربس_ابي_ورل": "openshift_client.base_verbs.api_url",
    "وبينشيفت_كلينت_أساس_فيربس_احذف": "openshift_client.base_verbs.delete",
    "وبينشيفت_كلينت_أساس_فيربس_احذف_بروجيكت": "openshift_client.base_verbs.delete_project",
    "وبينشيفت_كلينت_أساس_فيربس_بدء_بويلد": "openshift_client.base_verbs.start_build",
    "وبينشيفت_كلينت_أساس_فيربس_بويلد_بود_سيمبل": "openshift_client.base_verbs.build_pod_simple",
    "وبينشيفت_كلينت_أساس_فيربس_بويلد_سيرفيك_سيمبل": "openshift_client.base_verbs.build_service_simple",
    "وبينشيفت_كلينت_أساس_فيربس_بويلد_سيكريت_دوكيركونفيج": "openshift_client.base_verbs.build_secret_dockerconfig",
    "وبينشيفت_كلينت_أساس_فيربس_بويلد_سيكريت_دوكيركونفيجسون": "openshift_client.base_verbs.build_secret_dockerconfigjson",
    "وبينشيفت_كلينت_أساس_فيربس_بويلد_سيكريت_قاموس": "openshift_client.base_verbs.build_secret_dict",
    "وبينشيفت_كلينت_أساس_فيربس_بويلد_قائمة": "openshift_client.base_verbs.build_list",
    "وبينشيفت_كلينت_أساس_فيربس_بويلد_كونفيجماب_قاموس": "openshift_client.base_verbs.build_configmap_dict",
    "وبينشيفت_كلينت_أساس_فيربس_بويلد_يماجيستريم_سيمبل": "openshift_client.base_verbs.build_imagestream_simple",
    "وبينشيفت_كلينت_أساس_فيربس_جديد_اب": "openshift_client.base_verbs.new_app",
    "وبينشيفت_كلينت_أساس_فيربس_جديد_بروجيكت": "openshift_client.base_verbs.new_project",
    "وبينشيفت_كلينت_أساس_فيربس_جديد_بويلد": "openshift_client.base_verbs.new_build",
    "وبينشيفت_كلينت_أساس_فيربس_جلب_إعداد_كونتيكست": "openshift_client.base_verbs.get_config_context",
    "وبينشيفت_كلينت_أساس_فيربس_جلب_اوث_توكين": "openshift_client.base_verbs.get_auth_token",
    "وبينشيفت_كلينت_أساس_فيربس_جلب_بروجيكت_اسم": "openshift_client.base_verbs.get_project_name",
    "وبينشيفت_كلينت_أساس_فيربس_جلب_بود_ميتريكس": "openshift_client.base_verbs.get_pod_metrics",
    "وبينشيفت_كلينت_أساس_فيربس_جلب_بودس_حسب_نود": "openshift_client.base_verbs.get_pods_by_node",
    "وبينشيفت_كلينت_أساس_فيربس_جلب_جيتابل_كيندس": "openshift_client.base_verbs.get_gettable_kinds",
    "وبينشيفت_كلينت_أساس_فيربس_جلب_سيرفير_فيرسيون": "openshift_client.base_verbs.get_server_version",
    "وبينشيفت_كلينت_أساس_فيربس_جلب_سيرفيسيكاونت_اوث_توكين": "openshift_client.base_verbs.get_serviceaccount_auth_token",
    "وبينشيفت_كلينت_أساس_فيربس_جلب_كلينت_فيرسيون": "openshift_client.base_verbs.get_client_version",
    "وبينشيفت_كلينت_أساس_فيربس_حدّث_ابي_ريساورسيس": "openshift_client.base_verbs.update_api_resources",
    "وبينشيفت_كلينت_أساس_فيربس_درين_نود": "openshift_client.base_verbs.drain_node",
    "وبينشيفت_كلينت_أساس_فيربس_دومبينفو_ابيوبجيكت": "openshift_client.base_verbs.dumpinfo_apiobject",
    "وبينشيفت_كلينت_أساس_فيربس_دومبينفو_بروجيكت": "openshift_client.base_verbs.dumpinfo_project",
    "وبينشيفت_كلينت_أساس_فيربس_دومبينفو_سيستيم": "openshift_client.base_verbs.dumpinfo_system",
    "وبينشيفت_كلينت_أساس_فيربس_دومبينفو_نود": "openshift_client.base_verbs.dumpinfo_node",
    "وبينشيفت_كلينت_أساس_فيربس_ريبلاك": "openshift_client.base_verbs.replace",
    "وبينشيفت_كلينت_أساس_فيربس_لوجين": "openshift_client.base_verbs.login",
    "وبينشيفت_كلينت_أساس_فيربس_نود_سش_اويت": "openshift_client.base_verbs.node_ssh_await",
    "وبينشيفت_كلينت_أساس_فيربس_نود_سش_كلينت": "openshift_client.base_verbs.node_ssh_client",
    "وبينشيفت_كلينت_أساس_فيربس_نود_سش_كلينت_يكسيك": "openshift_client.base_verbs.node_ssh_client_exec",
    "وبينشيفت_كلينت_أساس_فيربس_وس_إعداد_كونتيكست": "openshift_client.base_verbs.use_config_context",
    "وبينشيفت_كلينت_أساس_فيربس_وهومي": "openshift_client.base_verbs.whoami",
    "وبينشيفت_كلينت_أساس_فيربس_يبرينت": "openshift_client.base_verbs.eprint",
    "وبينشيفت_كلينت_أساس_فيربس_يماج_ريجيستري_اوث_معلومات": "openshift_client.base_verbs.ImageRegistryAuthInfo",
    "وبينشيفت_كلينت_أساس_فيربس_ينفوك": "openshift_client.base_verbs.invoke",
    "وبينشيفت_كلينت_أساس_فيربس_ينفوك_إنشاء": "openshift_client.base_verbs.invoke_create",
    "وبينشيفت_كلينت_إعداد_احذف_كوبيكونفيج_سيرتيفكات_اوثوريتي": "openshift_client.config.remove_kubeconfig_certifcate_authority",
    "وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج": "openshift_client.config.get_kubeconfig",
    "وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_سيرتيفيكات_اوثوريتي_بيانات": "openshift_client.config.get_kubeconfig_certificate_authority_data",
    "وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_كلوستير": "openshift_client.config.get_kubeconfig_cluster",
    "وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_كلوستير_ناميس": "openshift_client.config.get_kubeconfig_cluster_names",
    "وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_كورينت_كلوستير_اسم": "openshift_client.config.get_kubeconfig_current_cluster_name",
    "وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_كورينت_كونتيكست_اسم": "openshift_client.config.get_kubeconfig_current_context_name",
    "وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_كونتيكست": "openshift_client.config.get_kubeconfig_context",
    "وبينشيفت_كلينت_إعداد_ضبط_كوبيكونفيج_سيرتيفيكات_اوثوريتي_بيانات": "openshift_client.config.set_kubeconfig_certificate_authority_data",
    "وبينشيفت_كلينت_إعداد_ضبط_كوبيكونفيج_ينسيكور_سكيب_تلس_فيريفي": "openshift_client.config.set_kubeconfig_insecure_skip_tls_verify",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت": "openshift_client.apiobject.APIObject",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_إنشاء": "openshift_client.apiobject.APIObject.create",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_إنشاء_ور_ريبلاك": "openshift_client.apiobject.APIObject.create_or_replace",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ابلي": "openshift_client.apiobject.APIObject.apply",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ابي_فيرسيون": "openshift_client.apiobject.APIObject.apiVersion",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ابي_فيرسيون_2": "openshift_client.apiobject.APIObject.api_version",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_احذف": "openshift_client.apiobject.APIObject.delete",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_اس_جسون": "openshift_client.apiobject.APIObject.as_json",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_اس_قاموس": "openshift_client.apiobject.APIObject.as_dict",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_اسم": "openshift_client.apiobject.APIObject.name",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ام_ي_ينفولفيد": "openshift_client.apiobject.APIObject.am_i_involved",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_انوتات": "openshift_client.apiobject.APIObject.annotate",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_باتش": "openshift_client.apiobject.APIObject.patch",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_بروسيس": "openshift_client.apiobject.APIObject.process",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_برينت_لوجس": "openshift_client.apiobject.APIObject.print_logs",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_جلب_انوتاتيون": "openshift_client.apiobject.APIObject.get_annotation",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_جلب_لابيل": "openshift_client.apiobject.APIObject.get_label",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_جلب_ونيد": "openshift_client.apiobject.APIObject.get_owned",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_جلب_يفينتس": "openshift_client.apiobject.APIObject.get_events",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_جمّع": "openshift_client.apiobject.APIObject.group",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_دو_ي_ون": "openshift_client.apiobject.APIObject.do_i_own",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ديسكريب": "openshift_client.apiobject.APIObject.describe",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ريبلاك": "openshift_client.apiobject.APIObject.replace",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ريساورك_فيرسيون": "openshift_client.apiobject.APIObject.resource_version",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ريفريش": "openshift_client.apiobject.APIObject.refresh",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ريلاتيد": "openshift_client.apiobject.APIObject.related",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_سيلف_سيليكتور": "openshift_client.apiobject.APIObject.self_selector",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_فقنام": "openshift_client.apiobject.APIObject.fqname",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_قكيند": "openshift_client.apiobject.APIObject.qkind",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_قنام": "openshift_client.apiobject.APIObject.qname",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_كورينت": "openshift_client.apiobject.APIObject.current",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_كيند": "openshift_client.apiobject.APIObject.kind",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_لابيل": "openshift_client.apiobject.APIObject.label",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_لوجس": "openshift_client.apiobject.APIObject.logs",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_موديفي_اند_ابلي": "openshift_client.apiobject.APIObject.modify_and_apply",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ناميسباك": "openshift_client.apiobject.APIObject.namespace",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_هل_كيند": "openshift_client.apiobject.APIObject.is_kind",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ويد": "openshift_client.apiobject.APIObject.uid",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_يكسيستس": "openshift_client.apiobject.APIObject.exists",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_يكسيكوت": "openshift_client.apiobject.APIObject.execute",
    "وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_يليمينتس": "openshift_client.apiobject.APIObject.elements",
    "وبينشيفت_كلينت_اكتيون_اكتيون": "openshift_client.action.Action",
    "وبينشيفت_كلينت_اكتيون_اكتيون_اس_جسون": "openshift_client.action.Action.as_json",
    "وبينشيفت_كلينت_اكتيون_اكتيون_اس_قاموس": "openshift_client.action.Action.as_dict",
    "وبينشيفت_كلينت_اكتيون_وك_اكتيون": "openshift_client.action.oc_action",
    "وبينشيفت_كلينت_اكتيون_يسكاب_ارج": "openshift_client.action.escape_arg",
    "وبينشيفت_كلينت_تيست_ابيوبجيكت_تيست_موديل": "openshift_client.test_apiobject.TestModel",
    "وبينشيفت_كلينت_تيست_ابيوبجيكت_تيست_موديل_تيست_كونتيكست": "openshift_client.test_apiobject.TestModel.test_context",
    "وبينشيفت_كلينت_تيست_ابيوبجيكت_تيست_موديل_تيست_يمبتي": "openshift_client.test_apiobject.TestModel.test_empty",
    "وبينشيفت_كلينت_تيست_سيليكتور_تيست_سيليكتور": "openshift_client.test_selector.TestSelector",
    "وبينشيفت_كلينت_تيست_سيليكتور_تيست_سيليكتور_تيست_ضبط_وبيراتيونس": "openshift_client.test_selector.TestSelector.test_set_operations",
    "وبينشيفت_كلينت_تيست_سيليكتور_تيست_سيليكتور_تيست_قنام_مطابقات": "openshift_client.test_selector.TestSelector.test_qname_matches",
    "وبينشيفت_كلينت_تيست_موديل_تيست_موديل": "openshift_client.test_model.TestModel",
    "وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_اكسيس": "openshift_client.test_model.TestModel.test_access",
    "وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_اكسيس_كاس_ينسينسيتيف": "openshift_client.test_model.TestModel.test_access_case_insensitive",
    "وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_بريميتيف": "openshift_client.test_model.TestModel.test_primitive",
    "وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_فالسي": "openshift_client.test_model.TestModel.test_falsey",
    "وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_قائمة_طابق": "openshift_client.test_model.TestModel.test_list_match",
    "وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_قاموس_طابق": "openshift_client.test_model.TestModel.test_dict_match",
    "وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_يمبتي": "openshift_client.test_model.TestModel.test_empty",
    "وبينشيفت_كلينت_تيست_وتيل_تيست_سيليكتور": "openshift_client.test_util.TestSelector",
    "وبينشيفت_كلينت_تيست_وتيل_تيست_سيليكتور_تيست_يكستراكت_نوميريكال_قيمة": "openshift_client.test_util.TestSelector.test_extract_numerical_value",
    "وبينشيفت_كلينت_تيست_وتيل_يسكلوس": "openshift_client.test_util.isclose",
    "وبينشيفت_كلينت_جلب_مودول_فيرسيون": "openshift_client.get_module_version",
    "وبينشيفت_كلينت_خطأ": "openshift_client.error",
    "وبينشيفت_كلينت_ديكوراتورس_يفيميرال_بروجيكت": "openshift_client.decorators.ephemeral_project",
    "وبينشيفت_كلينت_ستاتوس_هل_بفك_باوند": "openshift_client.status.is_pvc_bound",
    "وبينشيفت_كلينت_ستاتوس_هل_بود_رونينج": "openshift_client.status.is_pod_running",
    "وبينشيفت_كلينت_ستاتوس_هل_بود_سوكسيديد": "openshift_client.status.is_pod_succeeded",
    "وبينشيفت_كلينت_ستاتوس_هل_راوت_ادميتيد": "openshift_client.status.is_route_admitted",
    "وبينشيفت_كلينت_ستاتوس_هل_كريدينتيالسريكويست_بروفيسيونيد": "openshift_client.status.is_credentialsrequest_provisioned",
    "وبينشيفت_كلينت_ستاتوس_هل_نود_ريدي": "openshift_client.status.is_node_ready",
    "وبينشيفت_كلينت_ستاتوس_هل_وبيراتور_ريدي": "openshift_client.status.is_operator_ready",
    "وبينشيفت_كلينت_ستاتوس_هل_يماجيستريم_يمبورتيد": "openshift_client.status.is_imagestream_imported",
    "وبينشيفت_كلينت_موديل_إلى_موديل_ور_فال": "openshift_client.model.to_model_or_val",
    "وبينشيفت_كلينت_موديل_افتح_شيفت_بيثون_استثناء": "openshift_client.model.OpenShiftPythonException",
    "وبينشيفت_كلينت_موديل_افتح_شيفت_بيثون_استثناء_اتريبوتيس": "openshift_client.model.OpenShiftPythonException.attributes",
    "وبينشيفت_كلينت_موديل_افتح_شيفت_بيثون_استثناء_اس_قاموس": "openshift_client.model.OpenShiftPythonException.as_dict",
    "وبينشيفت_كلينت_موديل_افتح_شيفت_بيثون_استثناء_جلب_نتيجة": "openshift_client.model.OpenShiftPythonException.get_result",
    "وبينشيفت_كلينت_موديل_قائمة_موديل": "openshift_client.model.ListModel",
    "وبينشيفت_كلينت_موديل_قائمة_موديل_كان_طابق": "openshift_client.model.ListModel.can_match",
    "وبينشيفت_كلينت_موديل_موديل": "openshift_client.model.Model",
    "وبينشيفت_كلينت_موديل_موديل_خطأ": "openshift_client.model.ModelError",
    "وبينشيفت_كلينت_موديل_موديل_كان_طابق": "openshift_client.model.Model.can_match",
    "وبينشيفت_كلينت_موديل_ميسينج_موديل": "openshift_client.model.MissingModel",
    "وبينشيفت_كلينت_موديل_ميسينج_موديل_كان_طابق": "openshift_client.model.MissingModel.can_match",
    "وبينشيفت_كلينت_نامينج_API_ريساورك": "openshift_client.naming.APIResource",
    "وبينشيفت_كلينت_نامينج_بروسيس_ابي_ريساورسيس_اوتبوت": "openshift_client.naming.process_api_resources_output",
    "وبينشيفت_كلينت_نامينج_جلب_ابي_ريساورسيس_كيندس": "openshift_client.naming.get_api_resources_kinds",
    "وبينشيفت_كلينت_نامينج_ريجيستير_ابي_ريساورك": "openshift_client.naming.register_api_resource",
    "وبينشيفت_كلينت_نامينج_قسّم_فقن": "openshift_client.naming.split_fqn",
    "وبينشيفت_كلينت_نامينج_قنام_مطابقات": "openshift_client.naming.qname_matches",
    "وبينشيفت_كلينت_نامينج_كواليفي_اسم": "openshift_client.naming.qualify_name",
    "وبينشيفت_كلينت_نامينج_كيند_مطابقات": "openshift_client.naming.kind_matches",
    "وبينشيفت_كلينت_نامينج_نورماليز_كيند": "openshift_client.naming.normalize_kind",
    "وبينشيفت_كلينت_نامينج_نورماليز_كيندس": "openshift_client.naming.normalize_kinds",
    "وبينشيفت_كلينت_نتيجة_نتيجة": "openshift_client.result.Result",
    "وبينشيفت_كلينت_نتيجة_نتيجة_أضف_اكتيون": "openshift_client.result.Result.add_action",
    "وبينشيفت_كلينت_نتيجة_نتيجة_أضف_نتيجة": "openshift_client.result.Result.add_result",
    "وبينشيفت_كلينت_نتيجة_نتيجة_اس_جسون": "openshift_client.result.Result.as_json",
    "وبينشيفت_كلينت_نتيجة_نتيجة_اس_قاموس": "openshift_client.result.Result.as_dict",
    "وبينشيفت_كلينت_نتيجة_نتيجة_اكتيونس": "openshift_client.result.Result.actions",
    "وبينشيفت_كلينت_نتيجة_نتيجة_اوت": "openshift_client.result.Result.out",
    "وبينشيفت_كلينت_نتيجة_نتيجة_جلب_مهلة": "openshift_client.result.Result.get_timeout",
    "وبينشيفت_كلينت_نتيجة_نتيجة_ستاتوس": "openshift_client.result.Result.status",
    "وبينشيفت_كلينت_نتيجة_نتيجة_فيل_يف": "openshift_client.result.Result.fail_if",
    "وبينشيفت_كلينت_نتيجة_نتيجة_ير": "openshift_client.result.Result.err",
    "وبينشيفت_كلينت_وتيل_اوتبوت_كابتور": "openshift_client.util.OutputCapture",
    "وبينشيفت_كلينت_وتيل_برينت_ريبورت": "openshift_client.util.print_report",
    "وبينشيفت_كلينت_وتيل_برينت_ريبورت_ينتري": "openshift_client.util.print_report_entry",
    "وبينشيفت_كلينت_وتيل_برينت_لوجس": "openshift_client.util.print_logs",
    "وبينشيفت_كلينت_وتيل_تيمب_ملف": "openshift_client.util.TempFile",
    "وبينشيفت_كلينت_وتيل_تيمب_ملف_اقرأ": "openshift_client.util.TempFile.read",
    "وبينشيفت_كلينت_وتيل_تيمب_ملف_ديستروي": "openshift_client.util.TempFile.destroy",
    "وبينشيفت_كلينت_وتيل_تيمب_ملف_فلوش": "openshift_client.util.TempFile.flush",
    "وبينشيفت_كلينت_وتيل_قسّم_ناميس": "openshift_client.util.split_names",
    "وبينشيفت_كلينت_وتيل_مكدير_ب": "openshift_client.util.mkdir_p",
    "وبينشيفت_كلينت_وتيل_هل_كوليكتيون_نوع": "openshift_client.util.is_collection_type",
    "وبينشيفت_كلينت_وتيل_يكستراكت_نوميريكال_قيمة": "openshift_client.util.extract_numerical_value",
    "وبينشيفت_كلينت_وتيل_يندينت_أسطر": "openshift_client.util.indent_lines",
}

OPENSHIFT_CLIENT_CONSTS = {
    "وبينشيفت_كلينت_افتراضي_LOAD_سيستيم_HOST_KEYS": "openshift_client.DEFAULT_LOAD_SYSTEM_HOST_KEYS",
    "وبينشيفت_كلينت_افتراضي_SSH_AUTO_ADD": "openshift_client.DEFAULT_SSH_AUTO_ADD",
    "وبينشيفت_كلينت_افتراضي_SSH_PORT": "openshift_client.DEFAULT_SSH_PORT",
    "وبينشيفت_كلينت_جلوبال_SKIP_TLS_فيريفي": "openshift_client.GLOBAL_SKIP_TLS_VERIFY",
    "وبينشيفت_كلينت_ماستير_مهلة": "openshift_client.MASTER_TIMEOUT",
}

IMPORT_MODULES = ['openshift_client', 'openshift_client.action', 'openshift_client.ansible', 'openshift_client.apiobject', 'openshift_client.base_verbs', 'openshift_client.config', 'openshift_client.context', 'openshift_client.decorators', 'openshift_client.model', 'openshift_client.naming', 'openshift_client.result', 'openshift_client.selector', 'openshift_client.status', 'openshift_client.test_apiobject', 'openshift_client.test_model', 'openshift_client.test_selector', 'openshift_client.test_util', 'openshift_client.util']
IMPORT_CHECK = r"(?<![\w.])(?:openshift_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENSHIFT_CLIENT_HELP = [
    "# openshift_client - مكتبة openshift_client للغة APL",
]

_OPENSHIFT_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openshift_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENSHIFT_CLIENT_CONSTS:
        return OPENSHIFT_CLIENT_CONSTS[word]
    if word in OPENSHIFT_CLIENT_FUNCS:
        return OPENSHIFT_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENSHIFT_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENSHIFT_CLIENT_TOKEN.sub(_openshift_client_replace, text)
