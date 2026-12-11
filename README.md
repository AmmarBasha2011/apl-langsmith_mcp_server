# مكتبة langsmith_mcp_server للغة APL

مكتبة langsmith_mcp_server للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `langsmith_mcp_server`.

## التثبيت

```
عمار مكتبة تحميل langsmith_mcp_server
```

أو من داخل مشروعك:

```apl
استورد langsmith_mcp_server
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `langsmith_mcp_server`، فلازم تكون متسطبة:

```
pip install langsmith-mcp-server
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 35، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لانجسميث_مكب_سيرفير_سيرفير_مين` | `langsmith_mcp_server.server.main` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفير_هيلث_تشيك` | `langsmith_mcp_server.server.health_check` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_برومبتس_جلب_برومبت_تول` | `langsmith_mcp_server.services.tools.prompts.get_prompt_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_برومبتس_قائمة_برومبتس_تول` | `langsmith_mcp_server.services.tools.prompts.list_prompts_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_جلب_بروجيكت_رونس_إحصاءات_تول` | `langsmith_mcp_server.services.tools.traces.get_project_runs_stats_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_جلب_ثريد_هيستوري_تول` | `langsmith_mcp_server.services.tools.traces.get_thread_history_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_فيتش_تراك_تول` | `langsmith_mcp_server.services.tools.traces.fetch_trace_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_فيتش_رونس_باجيناتيد_تول` | `langsmith_mcp_server.services.tools.traces.fetch_runs_paginated_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_فيتش_رونس_تول` | `langsmith_mcp_server.services.tools.traces.fetch_runs_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_قائمة_بروجيكتس_تول` | `langsmith_mcp_server.services.tools.traces.list_projects_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_داتاسيتس_اقرأ_داتاسيت_تول` | `langsmith_mcp_server.services.tools.datasets.read_dataset_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_داتاسيتس_اقرأ_يكسامبل_تول` | `langsmith_mcp_server.services.tools.datasets.read_example_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_داتاسيتس_قائمة_داتاسيتس_تول` | `langsmith_mcp_server.services.tools.datasets.list_datasets_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_داتاسيتس_قائمة_يكسامبليس_تول` | `langsmith_mcp_server.services.tools.datasets.list_examples_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_وساج_جلب_بيلينج_وساج_تول` | `langsmith_mcp_server.services.tools.usage.get_billing_usage_tool` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_يكسبيريمينتس_قائمة_يكسبيريمينتس_تول` | `langsmith_mcp_server.services.tools.experiments.list_experiments_tool` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_باجيناتيون_باجينات_رونس` | `langsmith_mcp_server.common.pagination.paginate_runs` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_باجيناتيون_باجينات_ميساجيس` | `langsmith_mcp_server.common.pagination.paginate_messages` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_باجيناتيون_بويلد_باجيس_حسب_حرف_بودجيت` | `langsmith_mcp_server.common.pagination.build_pages_by_char_budget` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_فورماتيرس_فورمات_رونس_ويث_ميساجيس` | `langsmith_mcp_server.common.formatters.format_runs_with_messages` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_فورماتيرس_فورمات_ميساجيس` | `langsmith_mcp_server.common.formatters.format_messages` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_فورماتيرس_يكستراكت_ميساجيس_فروم_شغّل` | `langsmith_mcp_server.common.formatters.extract_messages_from_run` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_هيلبيرس_بويلد_تراك_تري` | `langsmith_mcp_server.common.helpers.build_trace_tree` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_هيلبيرس_جد_ين_قاموس` | `langsmith_mcp_server.common.helpers.find_in_dict` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_هيلبيرس_جلب_ابي_مفتاح_اند_يندبوينت_فروم_كونتيكست` | `langsmith_mcp_server.common.helpers.get_api_key_and_endpoint_from_context` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_هيلبيرس_جلب_كلينت_فروم_كونتيكست` | `langsmith_mcp_server.common.helpers.get_client_from_context` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_هيلبيرس_جلب_لانجراف_اب_هوست_اسم` | `langsmith_mcp_server.common.helpers.get_langgraph_app_host_name` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_هيلبيرس_جلب_لانجسميث_كلينت_فروم_ابي_مفتاح` | `langsmith_mcp_server.common.helpers.get_langsmith_client_from_api_key` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_هيلبيرس_صفّي_فيلدس` | `langsmith_mcp_server.common.helpers.filter_fields` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_هيلبيرس_عدد_تشاراكتيرس` | `langsmith_mcp_server.common.helpers.count_characters` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_هيلبيرس_عدد_فيلدس` | `langsmith_mcp_server.common.helpers.count_fields` | دالة |
| `لانجسميث_مكب_سيرفير_كومون_هيلبيرس_كونفيرت_ويدس_إلى_سترينجس` | `langsmith_mcp_server.common.helpers.convert_uuids_to_strings` | دالة |
| `لانجسميث_مكب_سيرفير_ميدليوار_API_مفتاح_ميدليوار` | `langsmith_mcp_server.middleware.APIKeyMiddleware` | دالة |
| `لانجسميث_مكب_سيرفير_ميدليوار_API_مفتاح_ميدليوار_ديسباتش` | `langsmith_mcp_server.middleware.APIKeyMiddleware.dispatch` | دالة |
| `لانجسميث_مكب_سيرفير_ميدليوار_جلب_ابي_مفتاح` | `langsmith_mcp_server.middleware.get_api_key` | دالة |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_MAX_CHARS_PER_PAGE_TRACE` | `langsmith_mcp_server.services.tools.traces.MAX_CHARS_PER_PAGE_TRACE` | ثابت |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_MAX_RUNS_PER_TRACE` | `langsmith_mcp_server.services.tools.traces.MAX_RUNS_PER_TRACE` | ثابت |
| `لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_لانجسميث_LIST_RUNS_MAX_LIMIT` | `langsmith_mcp_server.services.tools.traces.LANGSMITH_LIST_RUNS_MAX_LIMIT` | ثابت |
| `لانجسميث_مكب_سيرفير_كومون_باجيناتيون_MAX_RUNS_PER_TRACE` | `langsmith_mcp_server.common.pagination.MAX_RUNS_PER_TRACE` | ثابت |
| `لانجسميث_مكب_سيرفير_ميدليوار_HTTP_401_وناوثوريزيد` | `langsmith_mcp_server.middleware.HTTP_401_UNAUTHORIZED` | ثابت |
