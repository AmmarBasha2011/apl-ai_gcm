"""مولّد تلقائياً — مكتبة ai_gcm لـ APL.

مكتبة ai_gcm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ai_gcm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AI_GCM_FUNCS = {
    "مكتبة_كور_موديلس_كوميت_ميساج": "ai_gcm.core.models.CommitMessage",
    "مكتبة_كور_وتيلس_تشيك_موديل_افيلابيليتي": "ai_gcm.core.utils.check_model_availability",
    "مكتبة_كور_وتيلس_جلب_افيلابل_موديلس": "ai_gcm.core.utils.get_available_models",
    "مكتبة_كور_وتيلس_جلب_جيت_تشانجيس": "ai_gcm.core.utils.get_git_changes",
    "مكتبة_كور_وتيلس_جلب_جيت_ستاتوس": "ai_gcm.core.utils.get_git_status",
    "مكتبة_كور_وتيلس_جلب_كود_سوماري": "ai_gcm.core.utils.get_code_summary",
    "مكتبة_كور_وتيلس_جينيرات_كوميت_ميساج": "ai_gcm.core.utils.generate_commit_message",
    "مكتبة_كور_وتيلس_ستاج_كل_تشانجيس": "ai_gcm.core.utils.stage_all_changes",
    "مكتبة_كور_وتيلس_كوميت_تشانجيس": "ai_gcm.core.utils.commit_changes",
}

AI_GCM_CONSTS = {
    "مكتبة_كوماندس_كوميت_سوماري_MODEL": "ai_gcm.commands.commit.SUMMARY_MODEL",
    "مكتبة_كوماندس_كوميت_كوميت_MODEL": "ai_gcm.commands.commit.COMMIT_MODEL",
}

IMPORT_MODULES = ['ai_gcm', 'ai_gcm.commands.commit', 'ai_gcm.commands.generate', 'ai_gcm.core.models', 'ai_gcm.core.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ai_gcm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AI_GCM_HELP = [
    "# ai_gcm - مكتبة ai_gcm للغة APL",
]

_AI_GCM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ai_gcm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AI_GCM_CONSTS:
        return AI_GCM_CONSTS[word]
    if word in AI_GCM_FUNCS:
        return AI_GCM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AI_GCM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AI_GCM_TOKEN.sub(_ai_gcm_replace, text)
