"""مولّد تلقائياً — مكتبة flask_debugtoolbar لـ APL.

مكتبة flask_debugtoolbar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_debugtoolbar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_DEBUGTOOLBAR_FUNCS = {
    "فلاسك_ديبوجتولبار_بانيلس_إعداد_فارس_إعداد_فارس_ديبوج_بانيل": "flask_debugtoolbar.panels.config_vars.ConfigVarsDebugPanel",
    "فلاسك_ديبوجتولبار_بانيلس_إعداد_فارس_إعداد_فارس_ديبوج_بانيل_تيتل": "flask_debugtoolbar.panels.config_vars.ConfigVarsDebugPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_إعداد_فارس_إعداد_فارس_ديبوج_بانيل_كونتينت": "flask_debugtoolbar.panels.config_vars.ConfigVarsDebugPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_إعداد_فارس_إعداد_فارس_ديبوج_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.config_vars.ConfigVarsDebugPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_إعداد_فارس_إعداد_فارس_ديبوج_بانيل_ورل": "flask_debugtoolbar.panels.config_vars.ConfigVarsDebugPanel.url",
    "فلاسك_ديبوجتولبار_بانيلس_بروفيلير_بروفيلير_ديبوج_بانيل": "flask_debugtoolbar.panels.profiler.ProfilerDebugPanel",
    "فلاسك_ديبوجتولبار_بانيلس_بروفيلير_بروفيلير_ديبوج_بانيل_بروسيس_ريسبونس": "flask_debugtoolbar.panels.profiler.ProfilerDebugPanel.process_response",
    "فلاسك_ديبوجتولبار_بانيلس_بروفيلير_بروفيلير_ديبوج_بانيل_بروسيس_ريكويست": "flask_debugtoolbar.panels.profiler.ProfilerDebugPanel.process_request",
    "فلاسك_ديبوجتولبار_بانيلس_بروفيلير_بروفيلير_ديبوج_بانيل_بروسيس_عرض": "flask_debugtoolbar.panels.profiler.ProfilerDebugPanel.process_view",
    "فلاسك_ديبوجتولبار_بانيلس_بروفيلير_بروفيلير_ديبوج_بانيل_تيتل": "flask_debugtoolbar.panels.profiler.ProfilerDebugPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_بروفيلير_بروفيلير_ديبوج_بانيل_كونتينت": "flask_debugtoolbar.panels.profiler.ProfilerDebugPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_بروفيلير_بروفيلير_ديبوج_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.profiler.ProfilerDebugPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_بروفيلير_بروفيلير_ديبوج_بانيل_ناف_سوبتيتل": "flask_debugtoolbar.panels.profiler.ProfilerDebugPanel.nav_subtitle",
    "فلاسك_ديبوجتولبار_بانيلس_بروفيلير_بروفيلير_ديبوج_بانيل_ورل": "flask_debugtoolbar.panels.profiler.ProfilerDebugPanel.url",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_تيمبلات_بريفيو": "flask_debugtoolbar.panels.template.template_preview",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_تيمبلات_ديبوج_بانيل": "flask_debugtoolbar.panels.template.TemplateDebugPanel",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_تيمبلات_ديبوج_بانيل_تيتل": "flask_debugtoolbar.panels.template.TemplateDebugPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_تيمبلات_ديبوج_بانيل_جلب_ذاكرة_مؤقتة_فور_مفتاح": "flask_debugtoolbar.panels.template.TemplateDebugPanel.get_cache_for_key",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_تيمبلات_ديبوج_بانيل_كونتينت": "flask_debugtoolbar.panels.template.TemplateDebugPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_تيمبلات_ديبوج_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.template.TemplateDebugPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_تيمبلات_ديبوج_بانيل_ناف_سوبتيتل": "flask_debugtoolbar.panels.template.TemplateDebugPanel.nav_subtitle",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_تيمبلات_ديبوج_بانيل_ورل": "flask_debugtoolbar.panels.template.TemplateDebugPanel.url",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_تيمبلات_يديتور": "flask_debugtoolbar.panels.template.template_editor",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_ريكوير_ينابليد": "flask_debugtoolbar.panels.template.require_enabled",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_ساف_تيمبلات": "flask_debugtoolbar.panels.template.save_template",
    "فلاسك_ديبوجتولبار_بانيلس_تيمبلات_هل_يديتور_ينابليد": "flask_debugtoolbar.panels.template.is_editor_enabled",
    "فلاسك_ديبوجتولبار_بانيلس_تيمير_تيمير_ديبوج_بانيل": "flask_debugtoolbar.panels.timer.TimerDebugPanel",
    "فلاسك_ديبوجتولبار_بانيلس_تيمير_تيمير_ديبوج_بانيل_بروسيس_ريسبونس": "flask_debugtoolbar.panels.timer.TimerDebugPanel.process_response",
    "فلاسك_ديبوجتولبار_بانيلس_تيمير_تيمير_ديبوج_بانيل_بروسيس_ريكويست": "flask_debugtoolbar.panels.timer.TimerDebugPanel.process_request",
    "فلاسك_ديبوجتولبار_بانيلس_تيمير_تيمير_ديبوج_بانيل_تيتل": "flask_debugtoolbar.panels.timer.TimerDebugPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_تيمير_تيمير_ديبوج_بانيل_كونتينت": "flask_debugtoolbar.panels.timer.TimerDebugPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_تيمير_تيمير_ديبوج_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.timer.TimerDebugPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_تيمير_تيمير_ديبوج_بانيل_ناف_سوبتيتل": "flask_debugtoolbar.panels.timer.TimerDebugPanel.nav_subtitle",
    "فلاسك_ديبوجتولبار_بانيلس_تيمير_تيمير_ديبوج_بانيل_ورل": "flask_debugtoolbar.panels.timer.TimerDebugPanel.url",
    "فلاسك_ديبوجتولبار_بانيلس_ج_G_ديبوج_بانيل": "flask_debugtoolbar.panels.g.GDebugPanel",
    "فلاسك_ديبوجتولبار_بانيلس_ج_G_ديبوج_بانيل_تيتل": "flask_debugtoolbar.panels.g.GDebugPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_ج_G_ديبوج_بانيل_كونتينت": "flask_debugtoolbar.panels.g.GDebugPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_ج_G_ديبوج_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.g.GDebugPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_ج_G_ديبوج_بانيل_ورل": "flask_debugtoolbar.panels.g.GDebugPanel.url",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل": "flask_debugtoolbar.panels.DebugPanel",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل_بروسيس_ريسبونس": "flask_debugtoolbar.panels.DebugPanel.process_response",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل_بروسيس_ريكويست": "flask_debugtoolbar.panels.DebugPanel.process_request",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل_بروسيس_عرض": "flask_debugtoolbar.panels.DebugPanel.process_view",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل_تيتل": "flask_debugtoolbar.panels.DebugPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل_دوم_يد": "flask_debugtoolbar.panels.DebugPanel.dom_id",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل_ريندير": "flask_debugtoolbar.panels.DebugPanel.render",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل_كونتينت": "flask_debugtoolbar.panels.DebugPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.DebugPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل_ناف_سوبتيتل": "flask_debugtoolbar.panels.DebugPanel.nav_subtitle",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل_ورل": "flask_debugtoolbar.panels.DebugPanel.url",
    "فلاسك_ديبوجتولبار_بانيلس_ديبوج_بانيل_ينيت_اب": "flask_debugtoolbar.panels.DebugPanel.init_app",
    "فلاسك_ديبوجتولبار_بانيلس_راوت_قائمة_راوت_قائمة_ديبوج_بانيل": "flask_debugtoolbar.panels.route_list.RouteListDebugPanel",
    "فلاسك_ديبوجتولبار_بانيلس_راوت_قائمة_راوت_قائمة_ديبوج_بانيل_بروسيس_ريكويست": "flask_debugtoolbar.panels.route_list.RouteListDebugPanel.process_request",
    "فلاسك_ديبوجتولبار_بانيلس_راوت_قائمة_راوت_قائمة_ديبوج_بانيل_تيتل": "flask_debugtoolbar.panels.route_list.RouteListDebugPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_راوت_قائمة_راوت_قائمة_ديبوج_بانيل_كونتينت": "flask_debugtoolbar.panels.route_list.RouteListDebugPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_راوت_قائمة_راوت_قائمة_ديبوج_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.route_list.RouteListDebugPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_راوت_قائمة_راوت_قائمة_ديبوج_بانيل_ناف_سوبتيتل": "flask_debugtoolbar.panels.route_list.RouteListDebugPanel.nav_subtitle",
    "فلاسك_ديبوجتولبار_بانيلس_راوت_قائمة_راوت_قائمة_ديبوج_بانيل_ورل": "flask_debugtoolbar.panels.route_list.RouteListDebugPanel.url",
    "فلاسك_ديبوجتولبار_بانيلس_ريكويست_فارس_ريكويست_فارس_ديبوج_بانيل": "flask_debugtoolbar.panels.request_vars.RequestVarsDebugPanel",
    "فلاسك_ديبوجتولبار_بانيلس_ريكويست_فارس_ريكويست_فارس_ديبوج_بانيل_بروسيس_ريكويست": "flask_debugtoolbar.panels.request_vars.RequestVarsDebugPanel.process_request",
    "فلاسك_ديبوجتولبار_بانيلس_ريكويست_فارس_ريكويست_فارس_ديبوج_بانيل_بروسيس_عرض": "flask_debugtoolbar.panels.request_vars.RequestVarsDebugPanel.process_view",
    "فلاسك_ديبوجتولبار_بانيلس_ريكويست_فارس_ريكويست_فارس_ديبوج_بانيل_تيتل": "flask_debugtoolbar.panels.request_vars.RequestVarsDebugPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_ريكويست_فارس_ريكويست_فارس_ديبوج_بانيل_كونتينت": "flask_debugtoolbar.panels.request_vars.RequestVarsDebugPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_ريكويست_فارس_ريكويست_فارس_ديبوج_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.request_vars.RequestVarsDebugPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_ريكويست_فارس_ريكويست_فارس_ديبوج_بانيل_ورل": "flask_debugtoolbar.panels.request_vars.RequestVarsDebugPanel.url",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_SQL_التشيمي_ديبوج_بانيل": "flask_debugtoolbar.panels.sqlalchemy.SQLAlchemyDebugPanel",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_SQL_التشيمي_ديبوج_بانيل_تيتل": "flask_debugtoolbar.panels.sqlalchemy.SQLAlchemyDebugPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_SQL_التشيمي_ديبوج_بانيل_كونتينت": "flask_debugtoolbar.panels.sqlalchemy.SQLAlchemyDebugPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_SQL_التشيمي_ديبوج_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.sqlalchemy.SQLAlchemyDebugPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_SQL_التشيمي_ديبوج_بانيل_ناف_سوبتيتل": "flask_debugtoolbar.panels.sqlalchemy.SQLAlchemyDebugPanel.nav_subtitle",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_SQL_التشيمي_ديبوج_بانيل_ورل": "flask_debugtoolbar.panels.sqlalchemy.SQLAlchemyDebugPanel.url",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_جلب_كويريس": "flask_debugtoolbar.panels.sqlalchemy.get_queries",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_حمّل_كويري": "flask_debugtoolbar.panels.sqlalchemy.load_query",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_ريكوردينج_ينابليد": "flask_debugtoolbar.panels.sqlalchemy.recording_enabled",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_سقل_سيليكت": "flask_debugtoolbar.panels.sqlalchemy.sql_select",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_فرّغ_كويري": "flask_debugtoolbar.panels.sqlalchemy.dump_query",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_كويري_سيجنير": "flask_debugtoolbar.panels.sqlalchemy.query_signer",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_هل_افيلابل": "flask_debugtoolbar.panels.sqlalchemy.is_available",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_هل_سيليكت": "flask_debugtoolbar.panels.sqlalchemy.is_select",
    "فلاسك_ديبوجتولبار_بانيلس_سقلالتشيمي_يكستينسيون_وسيد": "flask_debugtoolbar.panels.sqlalchemy.extension_used",
    "فلاسك_ديبوجتولبار_بانيلس_فيرسيونس_فيرسيون_ديبوج_بانيل": "flask_debugtoolbar.panels.versions.VersionDebugPanel",
    "فلاسك_ديبوجتولبار_بانيلس_فيرسيونس_فيرسيون_ديبوج_بانيل_تيتل": "flask_debugtoolbar.panels.versions.VersionDebugPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_فيرسيونس_فيرسيون_ديبوج_بانيل_كونتينت": "flask_debugtoolbar.panels.versions.VersionDebugPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_فيرسيونس_فيرسيون_ديبوج_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.versions.VersionDebugPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_فيرسيونس_فيرسيون_ديبوج_بانيل_ناف_سوبتيتل": "flask_debugtoolbar.panels.versions.VersionDebugPanel.nav_subtitle",
    "فلاسك_ديبوجتولبار_بانيلس_فيرسيونس_فيرسيون_ديبوج_بانيل_ورل": "flask_debugtoolbar.panels.versions.VersionDebugPanel.url",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل": "flask_debugtoolbar.panels.logger.LoggingPanel",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل_بروسيس_ريكويست": "flask_debugtoolbar.panels.logger.LoggingPanel.process_request",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل_تيتل": "flask_debugtoolbar.panels.logger.LoggingPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل_جلب_اند_احذف": "flask_debugtoolbar.panels.logger.LoggingPanel.get_and_delete",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل_كونتينت": "flask_debugtoolbar.panels.logger.LoggingPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.logger.LoggingPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل_ناف_سوبتيتل": "flask_debugtoolbar.panels.logger.LoggingPanel.nav_subtitle",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_تسجيل_بانيل_ورل": "flask_debugtoolbar.panels.logger.LoggingPanel.url",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_ثريد_تراكينج_هاندلير": "flask_debugtoolbar.panels.logger.ThreadTrackingHandler",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_ثريد_تراكينج_هاندلير_امسح_ريكوردس": "flask_debugtoolbar.panels.logger.ThreadTrackingHandler.clear_records",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_ثريد_تراكينج_هاندلير_جلب_ريكوردس": "flask_debugtoolbar.panels.logger.ThreadTrackingHandler.get_records",
    "فلاسك_ديبوجتولبار_بانيلس_لوجير_ثريد_تراكينج_هاندلير_يميت": "flask_debugtoolbar.panels.logger.ThreadTrackingHandler.emit",
    "فلاسك_ديبوجتولبار_بانيلس_هيديرس_هيدير_ديبوج_بانيل": "flask_debugtoolbar.panels.headers.HeaderDebugPanel",
    "فلاسك_ديبوجتولبار_بانيلس_هيديرس_هيدير_ديبوج_بانيل_بروسيس_ريكويست": "flask_debugtoolbar.panels.headers.HeaderDebugPanel.process_request",
    "فلاسك_ديبوجتولبار_بانيلس_هيديرس_هيدير_ديبوج_بانيل_تيتل": "flask_debugtoolbar.panels.headers.HeaderDebugPanel.title",
    "فلاسك_ديبوجتولبار_بانيلس_هيديرس_هيدير_ديبوج_بانيل_كونتينت": "flask_debugtoolbar.panels.headers.HeaderDebugPanel.content",
    "فلاسك_ديبوجتولبار_بانيلس_هيديرس_هيدير_ديبوج_بانيل_ناف_تيتل": "flask_debugtoolbar.panels.headers.HeaderDebugPanel.nav_title",
    "فلاسك_ديبوجتولبار_بانيلس_هيديرس_هيدير_ديبوج_بانيل_ورل": "flask_debugtoolbar.panels.headers.HeaderDebugPanel.url",
    "فلاسك_ديبوجتولبار_تولبار_ديبوج_تولبار": "flask_debugtoolbar.toolbar.DebugToolbar",
    "فلاسك_ديبوجتولبار_تولبار_ديبوج_تولبار_إنشاء_بانيلس": "flask_debugtoolbar.toolbar.DebugToolbar.create_panels",
    "فلاسك_ديبوجتولبار_تولبار_ديبوج_تولبار_حمّل_بانيلس": "flask_debugtoolbar.toolbar.DebugToolbar.load_panels",
    "فلاسك_ديبوجتولبار_تولبار_ديبوج_تولبار_ريندير_تولبار": "flask_debugtoolbar.toolbar.DebugToolbar.render_toolbar",
    "فلاسك_ديبوجتولبار_ديبوج_تولبار_يكستينسيون": "flask_debugtoolbar.DebugToolbarExtension",
    "فلاسك_ديبوجتولبار_ديبوج_تولبار_يكستينسيون_بروسيس_ريسبونس": "flask_debugtoolbar.DebugToolbarExtension.process_response",
    "فلاسك_ديبوجتولبار_ديبوج_تولبار_يكستينسيون_بروسيس_ريكويست": "flask_debugtoolbar.DebugToolbarExtension.process_request",
    "فلاسك_ديبوجتولبار_ديبوج_تولبار_يكستينسيون_بروسيس_عرض": "flask_debugtoolbar.DebugToolbarExtension.process_view",
    "فلاسك_ديبوجتولبار_ديبوج_تولبار_يكستينسيون_تيردون_ريكويست": "flask_debugtoolbar.DebugToolbarExtension.teardown_request",
    "فلاسك_ديبوجتولبار_ديبوج_تولبار_يكستينسيون_ديسباتش_ريكويست": "flask_debugtoolbar.DebugToolbarExtension.dispatch_request",
    "فلاسك_ديبوجتولبار_ديبوج_تولبار_يكستينسيون_ريندير": "flask_debugtoolbar.DebugToolbarExtension.render",
    "فلاسك_ديبوجتولبار_ديبوج_تولبار_يكستينسيون_سيند_ستاتيك_ملف": "flask_debugtoolbar.DebugToolbarExtension.send_static_file",
    "فلاسك_ديبوجتولبار_ديبوج_تولبار_يكستينسيون_ينيت_اب": "flask_debugtoolbar.DebugToolbarExtension.init_app",
    "فلاسك_ديبوجتولبار_ريبلاك_ينسينسيتيف": "flask_debugtoolbar.replace_insensitive",
    "فلاسك_ديبوجتولبار_وتيلس_جزيب_ديكومبريس": "flask_debugtoolbar.utils.gzip_decompress",
    "فلاسك_ديبوجتولبار_وتيلس_جزيب_كومبريس": "flask_debugtoolbar.utils.gzip_compress",
    "فلاسك_ديبوجتولبار_وتيلس_ديكود_نص": "flask_debugtoolbar.utils.decode_text",
    "فلاسك_ديبوجتولبار_وتيلس_فورمات_سقل": "flask_debugtoolbar.utils.format_sql",
    "فلاسك_ديبوجتولبار_وتيلس_فورمات_فنام": "flask_debugtoolbar.utils.format_fname",
}

FLASK_DEBUGTOOLBAR_CONSTS = {
    "فلاسك_ديبوجتولبار_بانيلس_تيمير_HAVE_ريساورك": "flask_debugtoolbar.panels.timer.HAVE_RESOURCE",
    "فلاسك_ديبوجتولبار_وتيلس_HAVE_بيجمينتس": "flask_debugtoolbar.utils.HAVE_PYGMENTS",
    "فلاسك_ديبوجتولبار_وتيلس_HAVE_سقلبارس": "flask_debugtoolbar.utils.HAVE_SQLPARSE",
}

IMPORT_MODULES = ['flask_debugtoolbar', 'flask_debugtoolbar.panels', 'flask_debugtoolbar.panels.config_vars', 'flask_debugtoolbar.panels.g', 'flask_debugtoolbar.panels.headers', 'flask_debugtoolbar.panels.logger', 'flask_debugtoolbar.panels.profiler', 'flask_debugtoolbar.panels.request_vars', 'flask_debugtoolbar.panels.route_list', 'flask_debugtoolbar.panels.sqlalchemy', 'flask_debugtoolbar.panels.template', 'flask_debugtoolbar.panels.timer', 'flask_debugtoolbar.panels.versions', 'flask_debugtoolbar.toolbar', 'flask_debugtoolbar.utils']
IMPORT_CHECK = r"(?<![\w.])(?:flask_debugtoolbar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_DEBUGTOOLBAR_HELP = [
    "# flask_debugtoolbar - مكتبة flask_debugtoolbar للغة APL",
]

_FLASK_DEBUGTOOLBAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_debugtoolbar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_DEBUGTOOLBAR_CONSTS:
        return FLASK_DEBUGTOOLBAR_CONSTS[word]
    if word in FLASK_DEBUGTOOLBAR_FUNCS:
        return FLASK_DEBUGTOOLBAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_DEBUGTOOLBAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_DEBUGTOOLBAR_TOKEN.sub(_flask_debugtoolbar_replace, text)
