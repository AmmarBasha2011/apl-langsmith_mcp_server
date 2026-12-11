"""مولّد تلقائياً — مكتبة langsmith_mcp_server لـ APL.

مكتبة langsmith_mcp_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langsmith_mcp_server، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGSMITH_MCP_SERVER_FUNCS = {
    "لانجسميث_مكب_سيرفير_سيرفير_مين": "langsmith_mcp_server.server.main",
    "لانجسميث_مكب_سيرفير_سيرفير_هيلث_تشيك": "langsmith_mcp_server.server.health_check",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_برومبتس_جلب_برومبت_تول": "langsmith_mcp_server.services.tools.prompts.get_prompt_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_برومبتس_قائمة_برومبتس_تول": "langsmith_mcp_server.services.tools.prompts.list_prompts_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_جلب_بروجيكت_رونس_إحصاءات_تول": "langsmith_mcp_server.services.tools.traces.get_project_runs_stats_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_جلب_ثريد_هيستوري_تول": "langsmith_mcp_server.services.tools.traces.get_thread_history_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_فيتش_تراك_تول": "langsmith_mcp_server.services.tools.traces.fetch_trace_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_فيتش_رونس_باجيناتيد_تول": "langsmith_mcp_server.services.tools.traces.fetch_runs_paginated_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_فيتش_رونس_تول": "langsmith_mcp_server.services.tools.traces.fetch_runs_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_قائمة_بروجيكتس_تول": "langsmith_mcp_server.services.tools.traces.list_projects_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_داتاسيتس_اقرأ_داتاسيت_تول": "langsmith_mcp_server.services.tools.datasets.read_dataset_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_داتاسيتس_اقرأ_يكسامبل_تول": "langsmith_mcp_server.services.tools.datasets.read_example_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_داتاسيتس_قائمة_داتاسيتس_تول": "langsmith_mcp_server.services.tools.datasets.list_datasets_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_داتاسيتس_قائمة_يكسامبليس_تول": "langsmith_mcp_server.services.tools.datasets.list_examples_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_وساج_جلب_بيلينج_وساج_تول": "langsmith_mcp_server.services.tools.usage.get_billing_usage_tool",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_يكسبيريمينتس_قائمة_يكسبيريمينتس_تول": "langsmith_mcp_server.services.tools.experiments.list_experiments_tool",
    "لانجسميث_مكب_سيرفير_كومون_باجيناتيون_باجينات_رونس": "langsmith_mcp_server.common.pagination.paginate_runs",
    "لانجسميث_مكب_سيرفير_كومون_باجيناتيون_باجينات_ميساجيس": "langsmith_mcp_server.common.pagination.paginate_messages",
    "لانجسميث_مكب_سيرفير_كومون_باجيناتيون_بويلد_باجيس_حسب_حرف_بودجيت": "langsmith_mcp_server.common.pagination.build_pages_by_char_budget",
    "لانجسميث_مكب_سيرفير_كومون_فورماتيرس_فورمات_رونس_ويث_ميساجيس": "langsmith_mcp_server.common.formatters.format_runs_with_messages",
    "لانجسميث_مكب_سيرفير_كومون_فورماتيرس_فورمات_ميساجيس": "langsmith_mcp_server.common.formatters.format_messages",
    "لانجسميث_مكب_سيرفير_كومون_فورماتيرس_يكستراكت_ميساجيس_فروم_شغّل": "langsmith_mcp_server.common.formatters.extract_messages_from_run",
    "لانجسميث_مكب_سيرفير_كومون_هيلبيرس_بويلد_تراك_تري": "langsmith_mcp_server.common.helpers.build_trace_tree",
    "لانجسميث_مكب_سيرفير_كومون_هيلبيرس_جد_ين_قاموس": "langsmith_mcp_server.common.helpers.find_in_dict",
    "لانجسميث_مكب_سيرفير_كومون_هيلبيرس_جلب_ابي_مفتاح_اند_يندبوينت_فروم_كونتيكست": "langsmith_mcp_server.common.helpers.get_api_key_and_endpoint_from_context",
    "لانجسميث_مكب_سيرفير_كومون_هيلبيرس_جلب_كلينت_فروم_كونتيكست": "langsmith_mcp_server.common.helpers.get_client_from_context",
    "لانجسميث_مكب_سيرفير_كومون_هيلبيرس_جلب_لانجراف_اب_هوست_اسم": "langsmith_mcp_server.common.helpers.get_langgraph_app_host_name",
    "لانجسميث_مكب_سيرفير_كومون_هيلبيرس_جلب_لانجسميث_كلينت_فروم_ابي_مفتاح": "langsmith_mcp_server.common.helpers.get_langsmith_client_from_api_key",
    "لانجسميث_مكب_سيرفير_كومون_هيلبيرس_صفّي_فيلدس": "langsmith_mcp_server.common.helpers.filter_fields",
    "لانجسميث_مكب_سيرفير_كومون_هيلبيرس_عدد_تشاراكتيرس": "langsmith_mcp_server.common.helpers.count_characters",
    "لانجسميث_مكب_سيرفير_كومون_هيلبيرس_عدد_فيلدس": "langsmith_mcp_server.common.helpers.count_fields",
    "لانجسميث_مكب_سيرفير_كومون_هيلبيرس_كونفيرت_ويدس_إلى_سترينجس": "langsmith_mcp_server.common.helpers.convert_uuids_to_strings",
    "لانجسميث_مكب_سيرفير_ميدليوار_API_مفتاح_ميدليوار": "langsmith_mcp_server.middleware.APIKeyMiddleware",
    "لانجسميث_مكب_سيرفير_ميدليوار_API_مفتاح_ميدليوار_ديسباتش": "langsmith_mcp_server.middleware.APIKeyMiddleware.dispatch",
    "لانجسميث_مكب_سيرفير_ميدليوار_جلب_ابي_مفتاح": "langsmith_mcp_server.middleware.get_api_key",
}

LANGSMITH_MCP_SERVER_CONSTS = {
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_MAX_CHARS_PER_PAGE_TRACE": "langsmith_mcp_server.services.tools.traces.MAX_CHARS_PER_PAGE_TRACE",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_MAX_RUNS_PER_TRACE": "langsmith_mcp_server.services.tools.traces.MAX_RUNS_PER_TRACE",
    "لانجسميث_مكب_سيرفير_سيرفيسيس_تولس_تراسيس_لانجسميث_LIST_RUNS_MAX_LIMIT": "langsmith_mcp_server.services.tools.traces.LANGSMITH_LIST_RUNS_MAX_LIMIT",
    "لانجسميث_مكب_سيرفير_كومون_باجيناتيون_MAX_RUNS_PER_TRACE": "langsmith_mcp_server.common.pagination.MAX_RUNS_PER_TRACE",
    "لانجسميث_مكب_سيرفير_ميدليوار_HTTP_401_وناوثوريزيد": "langsmith_mcp_server.middleware.HTTP_401_UNAUTHORIZED",
}

IMPORT_MODULES = ['langsmith_mcp_server', 'langsmith_mcp_server.common.formatters', 'langsmith_mcp_server.common.helpers', 'langsmith_mcp_server.common.pagination', 'langsmith_mcp_server.middleware', 'langsmith_mcp_server.server', 'langsmith_mcp_server.services.register_prompts', 'langsmith_mcp_server.services.register_resources', 'langsmith_mcp_server.services.register_tools', 'langsmith_mcp_server.services.tools.datasets', 'langsmith_mcp_server.services.tools.experiments', 'langsmith_mcp_server.services.tools.prompts', 'langsmith_mcp_server.services.tools.traces', 'langsmith_mcp_server.services.tools.usage']
IMPORT_CHECK = r"(?<![\w.])(?:langsmith_mcp_server)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGSMITH_MCP_SERVER_HELP = [
    "# langsmith_mcp_server - مكتبة langsmith_mcp_server للغة APL",
]

_LANGSMITH_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langsmith_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGSMITH_MCP_SERVER_CONSTS:
        return LANGSMITH_MCP_SERVER_CONSTS[word]
    if word in LANGSMITH_MCP_SERVER_FUNCS:
        return LANGSMITH_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGSMITH_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGSMITH_MCP_SERVER_TOKEN.sub(_langsmith_mcp_server_replace, text)
