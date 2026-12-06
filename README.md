# مكتبة openshift_client للغة APL

مكتبة openshift_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `openshift_client`.

## التثبيت

```
عمار مكتبة تحميل openshift_client
```

أو من داخل مشروعك:

```apl
استورد openshift_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `openshift_client`، فلازم تكون متسطبة:

```
pip install openshift-client
```

## الكلمات اللي بتضيفها

**178 عنصراً عربياً** (الدوال: 173، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبينشيفت_كلينت_أساس_فيربس_إنشاء` | `openshift_client.base_verbs.create` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_ابلي` | `openshift_client.base_verbs.apply` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_ابي_ورل` | `openshift_client.base_verbs.api_url` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_احذف` | `openshift_client.base_verbs.delete` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_احذف_بروجيكت` | `openshift_client.base_verbs.delete_project` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_بدء_بويلد` | `openshift_client.base_verbs.start_build` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_بويلد_بود_سيمبل` | `openshift_client.base_verbs.build_pod_simple` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_بويلد_سيرفيك_سيمبل` | `openshift_client.base_verbs.build_service_simple` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_بويلد_سيكريت_دوكيركونفيج` | `openshift_client.base_verbs.build_secret_dockerconfig` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_بويلد_سيكريت_دوكيركونفيجسون` | `openshift_client.base_verbs.build_secret_dockerconfigjson` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_بويلد_سيكريت_قاموس` | `openshift_client.base_verbs.build_secret_dict` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_بويلد_قائمة` | `openshift_client.base_verbs.build_list` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_بويلد_كونفيجماب_قاموس` | `openshift_client.base_verbs.build_configmap_dict` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_بويلد_يماجيستريم_سيمبل` | `openshift_client.base_verbs.build_imagestream_simple` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جديد_اب` | `openshift_client.base_verbs.new_app` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جديد_بروجيكت` | `openshift_client.base_verbs.new_project` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جديد_بويلد` | `openshift_client.base_verbs.new_build` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جلب_إعداد_كونتيكست` | `openshift_client.base_verbs.get_config_context` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جلب_اوث_توكين` | `openshift_client.base_verbs.get_auth_token` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جلب_بروجيكت_اسم` | `openshift_client.base_verbs.get_project_name` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جلب_بود_ميتريكس` | `openshift_client.base_verbs.get_pod_metrics` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جلب_بودس_حسب_نود` | `openshift_client.base_verbs.get_pods_by_node` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جلب_جيتابل_كيندس` | `openshift_client.base_verbs.get_gettable_kinds` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جلب_سيرفير_فيرسيون` | `openshift_client.base_verbs.get_server_version` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جلب_سيرفيسيكاونت_اوث_توكين` | `openshift_client.base_verbs.get_serviceaccount_auth_token` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_جلب_كلينت_فيرسيون` | `openshift_client.base_verbs.get_client_version` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_حدّث_ابي_ريساورسيس` | `openshift_client.base_verbs.update_api_resources` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_درين_نود` | `openshift_client.base_verbs.drain_node` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_دومبينفو_ابيوبجيكت` | `openshift_client.base_verbs.dumpinfo_apiobject` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_دومبينفو_بروجيكت` | `openshift_client.base_verbs.dumpinfo_project` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_دومبينفو_سيستيم` | `openshift_client.base_verbs.dumpinfo_system` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_دومبينفو_نود` | `openshift_client.base_verbs.dumpinfo_node` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_ريبلاك` | `openshift_client.base_verbs.replace` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_لوجين` | `openshift_client.base_verbs.login` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_نود_سش_اويت` | `openshift_client.base_verbs.node_ssh_await` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_نود_سش_كلينت` | `openshift_client.base_verbs.node_ssh_client` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_نود_سش_كلينت_يكسيك` | `openshift_client.base_verbs.node_ssh_client_exec` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_وس_إعداد_كونتيكست` | `openshift_client.base_verbs.use_config_context` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_وهومي` | `openshift_client.base_verbs.whoami` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_يبرينت` | `openshift_client.base_verbs.eprint` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_يماج_ريجيستري_اوث_معلومات` | `openshift_client.base_verbs.ImageRegistryAuthInfo` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_ينفوك` | `openshift_client.base_verbs.invoke` | دالة |
| `وبينشيفت_كلينت_أساس_فيربس_ينفوك_إنشاء` | `openshift_client.base_verbs.invoke_create` | دالة |
| `وبينشيفت_كلينت_إعداد_احذف_كوبيكونفيج_سيرتيفكات_اوثوريتي` | `openshift_client.config.remove_kubeconfig_certifcate_authority` | دالة |
| `وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج` | `openshift_client.config.get_kubeconfig` | دالة |
| `وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_سيرتيفيكات_اوثوريتي_بيانات` | `openshift_client.config.get_kubeconfig_certificate_authority_data` | دالة |
| `وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_كلوستير` | `openshift_client.config.get_kubeconfig_cluster` | دالة |
| `وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_كلوستير_ناميس` | `openshift_client.config.get_kubeconfig_cluster_names` | دالة |
| `وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_كورينت_كلوستير_اسم` | `openshift_client.config.get_kubeconfig_current_cluster_name` | دالة |
| `وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_كورينت_كونتيكست_اسم` | `openshift_client.config.get_kubeconfig_current_context_name` | دالة |
| `وبينشيفت_كلينت_إعداد_جلب_كوبيكونفيج_كونتيكست` | `openshift_client.config.get_kubeconfig_context` | دالة |
| `وبينشيفت_كلينت_إعداد_ضبط_كوبيكونفيج_سيرتيفيكات_اوثوريتي_بيانات` | `openshift_client.config.set_kubeconfig_certificate_authority_data` | دالة |
| `وبينشيفت_كلينت_إعداد_ضبط_كوبيكونفيج_ينسيكور_سكيب_تلس_فيريفي` | `openshift_client.config.set_kubeconfig_insecure_skip_tls_verify` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت` | `openshift_client.apiobject.APIObject` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_إنشاء` | `openshift_client.apiobject.APIObject.create` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_إنشاء_ور_ريبلاك` | `openshift_client.apiobject.APIObject.create_or_replace` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ابلي` | `openshift_client.apiobject.APIObject.apply` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ابي_فيرسيون` | `openshift_client.apiobject.APIObject.apiVersion` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ابي_فيرسيون_2` | `openshift_client.apiobject.APIObject.api_version` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_احذف` | `openshift_client.apiobject.APIObject.delete` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_اس_جسون` | `openshift_client.apiobject.APIObject.as_json` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_اس_قاموس` | `openshift_client.apiobject.APIObject.as_dict` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_اسم` | `openshift_client.apiobject.APIObject.name` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ام_ي_ينفولفيد` | `openshift_client.apiobject.APIObject.am_i_involved` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_انوتات` | `openshift_client.apiobject.APIObject.annotate` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_باتش` | `openshift_client.apiobject.APIObject.patch` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_بروسيس` | `openshift_client.apiobject.APIObject.process` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_برينت_لوجس` | `openshift_client.apiobject.APIObject.print_logs` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_جلب_انوتاتيون` | `openshift_client.apiobject.APIObject.get_annotation` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_جلب_لابيل` | `openshift_client.apiobject.APIObject.get_label` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_جلب_ونيد` | `openshift_client.apiobject.APIObject.get_owned` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_جلب_يفينتس` | `openshift_client.apiobject.APIObject.get_events` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_جمّع` | `openshift_client.apiobject.APIObject.group` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_دو_ي_ون` | `openshift_client.apiobject.APIObject.do_i_own` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ديسكريب` | `openshift_client.apiobject.APIObject.describe` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ريبلاك` | `openshift_client.apiobject.APIObject.replace` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ريساورك_فيرسيون` | `openshift_client.apiobject.APIObject.resource_version` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ريفريش` | `openshift_client.apiobject.APIObject.refresh` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ريلاتيد` | `openshift_client.apiobject.APIObject.related` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_سيلف_سيليكتور` | `openshift_client.apiobject.APIObject.self_selector` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_فقنام` | `openshift_client.apiobject.APIObject.fqname` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_قكيند` | `openshift_client.apiobject.APIObject.qkind` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_قنام` | `openshift_client.apiobject.APIObject.qname` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_كورينت` | `openshift_client.apiobject.APIObject.current` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_كيند` | `openshift_client.apiobject.APIObject.kind` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_لابيل` | `openshift_client.apiobject.APIObject.label` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_لوجس` | `openshift_client.apiobject.APIObject.logs` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_موديفي_اند_ابلي` | `openshift_client.apiobject.APIObject.modify_and_apply` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ناميسباك` | `openshift_client.apiobject.APIObject.namespace` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_هل_كيند` | `openshift_client.apiobject.APIObject.is_kind` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_ويد` | `openshift_client.apiobject.APIObject.uid` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_يكسيستس` | `openshift_client.apiobject.APIObject.exists` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_يكسيكوت` | `openshift_client.apiobject.APIObject.execute` | دالة |
| `وبينشيفت_كلينت_ابيوبجيكت_API_وبجيكت_يليمينتس` | `openshift_client.apiobject.APIObject.elements` | دالة |
| `وبينشيفت_كلينت_اكتيون_اكتيون` | `openshift_client.action.Action` | دالة |
| `وبينشيفت_كلينت_اكتيون_اكتيون_اس_جسون` | `openshift_client.action.Action.as_json` | دالة |
| `وبينشيفت_كلينت_اكتيون_اكتيون_اس_قاموس` | `openshift_client.action.Action.as_dict` | دالة |
| `وبينشيفت_كلينت_اكتيون_وك_اكتيون` | `openshift_client.action.oc_action` | دالة |
| `وبينشيفت_كلينت_اكتيون_يسكاب_ارج` | `openshift_client.action.escape_arg` | دالة |
| `وبينشيفت_كلينت_تيست_ابيوبجيكت_تيست_موديل` | `openshift_client.test_apiobject.TestModel` | دالة |
| `وبينشيفت_كلينت_تيست_ابيوبجيكت_تيست_موديل_تيست_كونتيكست` | `openshift_client.test_apiobject.TestModel.test_context` | دالة |
| `وبينشيفت_كلينت_تيست_ابيوبجيكت_تيست_موديل_تيست_يمبتي` | `openshift_client.test_apiobject.TestModel.test_empty` | دالة |
| `وبينشيفت_كلينت_تيست_سيليكتور_تيست_سيليكتور` | `openshift_client.test_selector.TestSelector` | دالة |
| `وبينشيفت_كلينت_تيست_سيليكتور_تيست_سيليكتور_تيست_ضبط_وبيراتيونس` | `openshift_client.test_selector.TestSelector.test_set_operations` | دالة |
| `وبينشيفت_كلينت_تيست_سيليكتور_تيست_سيليكتور_تيست_قنام_مطابقات` | `openshift_client.test_selector.TestSelector.test_qname_matches` | دالة |
| `وبينشيفت_كلينت_تيست_موديل_تيست_موديل` | `openshift_client.test_model.TestModel` | دالة |
| `وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_اكسيس` | `openshift_client.test_model.TestModel.test_access` | دالة |
| `وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_اكسيس_كاس_ينسينسيتيف` | `openshift_client.test_model.TestModel.test_access_case_insensitive` | دالة |
| `وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_بريميتيف` | `openshift_client.test_model.TestModel.test_primitive` | دالة |
| `وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_فالسي` | `openshift_client.test_model.TestModel.test_falsey` | دالة |
| `وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_قائمة_طابق` | `openshift_client.test_model.TestModel.test_list_match` | دالة |
| `وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_قاموس_طابق` | `openshift_client.test_model.TestModel.test_dict_match` | دالة |
| `وبينشيفت_كلينت_تيست_موديل_تيست_موديل_تيست_يمبتي` | `openshift_client.test_model.TestModel.test_empty` | دالة |
| `وبينشيفت_كلينت_تيست_وتيل_تيست_سيليكتور` | `openshift_client.test_util.TestSelector` | دالة |
| `وبينشيفت_كلينت_تيست_وتيل_تيست_سيليكتور_تيست_يكستراكت_نوميريكال_قيمة` | `openshift_client.test_util.TestSelector.test_extract_numerical_value` | دالة |
| `وبينشيفت_كلينت_تيست_وتيل_يسكلوس` | `openshift_client.test_util.isclose` | دالة |
| `وبينشيفت_كلينت_جلب_مودول_فيرسيون` | `openshift_client.get_module_version` | دالة |
| `وبينشيفت_كلينت_خطأ` | `openshift_client.error` | دالة |
| `وبينشيفت_كلينت_ديكوراتورس_يفيميرال_بروجيكت` | `openshift_client.decorators.ephemeral_project` | دالة |
| `وبينشيفت_كلينت_ستاتوس_هل_بفك_باوند` | `openshift_client.status.is_pvc_bound` | دالة |
| `وبينشيفت_كلينت_ستاتوس_هل_بود_رونينج` | `openshift_client.status.is_pod_running` | دالة |
| `وبينشيفت_كلينت_ستاتوس_هل_بود_سوكسيديد` | `openshift_client.status.is_pod_succeeded` | دالة |
| `وبينشيفت_كلينت_ستاتوس_هل_راوت_ادميتيد` | `openshift_client.status.is_route_admitted` | دالة |
| `وبينشيفت_كلينت_ستاتوس_هل_كريدينتيالسريكويست_بروفيسيونيد` | `openshift_client.status.is_credentialsrequest_provisioned` | دالة |
| `وبينشيفت_كلينت_ستاتوس_هل_نود_ريدي` | `openshift_client.status.is_node_ready` | دالة |
| `وبينشيفت_كلينت_ستاتوس_هل_وبيراتور_ريدي` | `openshift_client.status.is_operator_ready` | دالة |
| `وبينشيفت_كلينت_ستاتوس_هل_يماجيستريم_يمبورتيد` | `openshift_client.status.is_imagestream_imported` | دالة |
| `وبينشيفت_كلينت_موديل_إلى_موديل_ور_فال` | `openshift_client.model.to_model_or_val` | دالة |
| `وبينشيفت_كلينت_موديل_افتح_شيفت_بيثون_استثناء` | `openshift_client.model.OpenShiftPythonException` | دالة |
| `وبينشيفت_كلينت_موديل_افتح_شيفت_بيثون_استثناء_اتريبوتيس` | `openshift_client.model.OpenShiftPythonException.attributes` | دالة |
| `وبينشيفت_كلينت_موديل_افتح_شيفت_بيثون_استثناء_اس_قاموس` | `openshift_client.model.OpenShiftPythonException.as_dict` | دالة |
| `وبينشيفت_كلينت_موديل_افتح_شيفت_بيثون_استثناء_جلب_نتيجة` | `openshift_client.model.OpenShiftPythonException.get_result` | دالة |
| `وبينشيفت_كلينت_موديل_قائمة_موديل` | `openshift_client.model.ListModel` | دالة |
| `وبينشيفت_كلينت_موديل_قائمة_موديل_كان_طابق` | `openshift_client.model.ListModel.can_match` | دالة |
| `وبينشيفت_كلينت_موديل_موديل` | `openshift_client.model.Model` | دالة |
| `وبينشيفت_كلينت_موديل_موديل_خطأ` | `openshift_client.model.ModelError` | دالة |
| `وبينشيفت_كلينت_موديل_موديل_كان_طابق` | `openshift_client.model.Model.can_match` | دالة |
| `وبينشيفت_كلينت_موديل_ميسينج_موديل` | `openshift_client.model.MissingModel` | دالة |
| `وبينشيفت_كلينت_موديل_ميسينج_موديل_كان_طابق` | `openshift_client.model.MissingModel.can_match` | دالة |
| `وبينشيفت_كلينت_نامينج_API_ريساورك` | `openshift_client.naming.APIResource` | دالة |
| `وبينشيفت_كلينت_نامينج_بروسيس_ابي_ريساورسيس_اوتبوت` | `openshift_client.naming.process_api_resources_output` | دالة |
| `وبينشيفت_كلينت_نامينج_جلب_ابي_ريساورسيس_كيندس` | `openshift_client.naming.get_api_resources_kinds` | دالة |
| `وبينشيفت_كلينت_نامينج_ريجيستير_ابي_ريساورك` | `openshift_client.naming.register_api_resource` | دالة |
| `وبينشيفت_كلينت_نامينج_قسّم_فقن` | `openshift_client.naming.split_fqn` | دالة |
| `وبينشيفت_كلينت_نامينج_قنام_مطابقات` | `openshift_client.naming.qname_matches` | دالة |
| `وبينشيفت_كلينت_نامينج_كواليفي_اسم` | `openshift_client.naming.qualify_name` | دالة |
| `وبينشيفت_كلينت_نامينج_كيند_مطابقات` | `openshift_client.naming.kind_matches` | دالة |
| `وبينشيفت_كلينت_نامينج_نورماليز_كيند` | `openshift_client.naming.normalize_kind` | دالة |
| `وبينشيفت_كلينت_نامينج_نورماليز_كيندس` | `openshift_client.naming.normalize_kinds` | دالة |
| `وبينشيفت_كلينت_نتيجة_نتيجة` | `openshift_client.result.Result` | دالة |
| `وبينشيفت_كلينت_نتيجة_نتيجة_أضف_اكتيون` | `openshift_client.result.Result.add_action` | دالة |
| `وبينشيفت_كلينت_نتيجة_نتيجة_أضف_نتيجة` | `openshift_client.result.Result.add_result` | دالة |
| `وبينشيفت_كلينت_نتيجة_نتيجة_اس_جسون` | `openshift_client.result.Result.as_json` | دالة |
| `وبينشيفت_كلينت_نتيجة_نتيجة_اس_قاموس` | `openshift_client.result.Result.as_dict` | دالة |
| `وبينشيفت_كلينت_نتيجة_نتيجة_اكتيونس` | `openshift_client.result.Result.actions` | دالة |
| `وبينشيفت_كلينت_نتيجة_نتيجة_اوت` | `openshift_client.result.Result.out` | دالة |
| `وبينشيفت_كلينت_نتيجة_نتيجة_جلب_مهلة` | `openshift_client.result.Result.get_timeout` | دالة |
| `وبينشيفت_كلينت_نتيجة_نتيجة_ستاتوس` | `openshift_client.result.Result.status` | دالة |
| `وبينشيفت_كلينت_نتيجة_نتيجة_فيل_يف` | `openshift_client.result.Result.fail_if` | دالة |
| `وبينشيفت_كلينت_نتيجة_نتيجة_ير` | `openshift_client.result.Result.err` | دالة |
| `وبينشيفت_كلينت_وتيل_اوتبوت_كابتور` | `openshift_client.util.OutputCapture` | دالة |
| `وبينشيفت_كلينت_وتيل_برينت_ريبورت` | `openshift_client.util.print_report` | دالة |
| `وبينشيفت_كلينت_وتيل_برينت_ريبورت_ينتري` | `openshift_client.util.print_report_entry` | دالة |
| `وبينشيفت_كلينت_وتيل_برينت_لوجس` | `openshift_client.util.print_logs` | دالة |
| `وبينشيفت_كلينت_وتيل_تيمب_ملف` | `openshift_client.util.TempFile` | دالة |
| `وبينشيفت_كلينت_وتيل_تيمب_ملف_اقرأ` | `openshift_client.util.TempFile.read` | دالة |
| `وبينشيفت_كلينت_وتيل_تيمب_ملف_ديستروي` | `openshift_client.util.TempFile.destroy` | دالة |
| `وبينشيفت_كلينت_وتيل_تيمب_ملف_فلوش` | `openshift_client.util.TempFile.flush` | دالة |
| `وبينشيفت_كلينت_وتيل_قسّم_ناميس` | `openshift_client.util.split_names` | دالة |
| `وبينشيفت_كلينت_وتيل_مكدير_ب` | `openshift_client.util.mkdir_p` | دالة |
| `وبينشيفت_كلينت_وتيل_هل_كوليكتيون_نوع` | `openshift_client.util.is_collection_type` | دالة |
| `وبينشيفت_كلينت_وتيل_يكستراكت_نوميريكال_قيمة` | `openshift_client.util.extract_numerical_value` | دالة |
| `وبينشيفت_كلينت_وتيل_يندينت_أسطر` | `openshift_client.util.indent_lines` | دالة |
| `وبينشيفت_كلينت_افتراضي_LOAD_سيستيم_HOST_KEYS` | `openshift_client.DEFAULT_LOAD_SYSTEM_HOST_KEYS` | ثابت |
| `وبينشيفت_كلينت_افتراضي_SSH_AUTO_ADD` | `openshift_client.DEFAULT_SSH_AUTO_ADD` | ثابت |
| `وبينشيفت_كلينت_افتراضي_SSH_PORT` | `openshift_client.DEFAULT_SSH_PORT` | ثابت |
| `وبينشيفت_كلينت_جلوبال_SKIP_TLS_فيريفي` | `openshift_client.GLOBAL_SKIP_TLS_VERIFY` | ثابت |
| `وبينشيفت_كلينت_ماستير_مهلة` | `openshift_client.MASTER_TIMEOUT` | ثابت |
