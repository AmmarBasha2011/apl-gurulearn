"""مولّد تلقائياً — مكتبة gurulearn لـ APL.

مكتبة gurulearn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gurulearn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GURULEARN_FUNCS = {
    "جوروليرن_تشات_فلو_سيسيون_حالة": "gurulearn.ChatFlow.SessionState",
    "جوروليرن_تشات_فلو_فلو_بوت": "gurulearn.ChatFlow.FlowBot",
    "جوروليرن_تشات_فلو_فلو_بوت_أضف": "gurulearn.ChatFlow.FlowBot.add",
    "جوروليرن_تشات_فلو_فلو_بوت_أضف_بيرسونال_معلومات": "gurulearn.ChatFlow.FlowBot.add_personal_info",
    "جوروليرن_تشات_فلو_فلو_بوت_بروسيس": "gurulearn.ChatFlow.FlowBot.process",
    "جوروليرن_تشات_فلو_فلو_بوت_جلب_سوجيستيونس": "gurulearn.ChatFlow.FlowBot.get_suggestions",
    "جوروليرن_تشات_فلو_فلو_بوت_جلب_سيسيون_بيانات": "gurulearn.ChatFlow.FlowBot.get_session_data",
    "جوروليرن_تشات_فلو_فلو_بوت_ريسيت_سيسيون": "gurulearn.ChatFlow.FlowBot.reset_session",
    "جوروليرن_تشات_فلو_فلو_بوت_فاليدات": "gurulearn.ChatFlow.FlowBot.validate",
    "جوروليرن_تشات_فلو_فلو_بوت_فينيش": "gurulearn.ChatFlow.FlowBot.finish",
    "جوروليرن_تشات_فلو_فلو_بوت_يكسبورت_هيستوري": "gurulearn.ChatFlow.FlowBot.export_history",
    "جوروليرن_تشات_فلو_فلو_ريسبونس": "gurulearn.ChatFlow.FlowResponse",
    "جوروليرن_تشيك_ديبيندينسيس": "gurulearn.check_dependencies",
    "جوروليرن_كت_سكان_CT_سكان_بروسيسور": "gurulearn.CtScan.CTScanProcessor",
    "جوروليرن_كت_سكان_CT_سكان_بروسيسور_بروسيس_باتش": "gurulearn.CtScan.CTScanProcessor.process_batch",
    "جوروليرن_كت_سكان_CT_سكان_بروسيسور_بروسيس_كت_سكان": "gurulearn.CtScan.CTScanProcessor.process_ct_scan",
    "جوروليرن_كت_سكان_CT_سكان_بروسيسور_بيلاتيرال_دينويس": "gurulearn.CtScan.CTScanProcessor.bilateral_denoise",
    "جوروليرن_كت_سكان_CT_سكان_بروسيسور_شاربين": "gurulearn.CtScan.CTScanProcessor.sharpen",
    "جوروليرن_كت_سكان_CT_سكان_بروسيسور_كومبار_يماجيس": "gurulearn.CtScan.CTScanProcessor.compare_images",
    "جوروليرن_كت_سكان_CT_سكان_بروسيسور_وسيط_دينويس": "gurulearn.CtScan.CTScanProcessor.median_denoise",
    "جوروليرن_كت_سكان_CT_سكان_بروسيسور_يفالوات_كواليتي": "gurulearn.CtScan.CTScanProcessor.evaluate_quality",
    "جوروليرن_كت_سكان_CT_سكان_بروسيسور_ينهانسيد_دينويس": "gurulearn.CtScan.CTScanProcessor.enhanced_denoise",
    "جوروليرن_كت_سكان_CT_سكان_بروسيسور_ينهانك_كونتراست": "gurulearn.CtScan.CTScanProcessor.enhance_contrast",
    "جوروليرن_كت_سكان_بروسيسينج_نتيجة": "gurulearn.CtScan.ProcessingResult",
    "جوروليرن_كت_سكان_كواليتي_ميتريكس": "gurulearn.CtScan.QualityMetrics",
    "جوروليرن_كت_سكان_كواليتي_ميتريكس_إلى_قاموس": "gurulearn.CtScan.QualityMetrics.to_dict",
    "جوروليرن_ماتشين_ليرنينج_ML_موديل_اناليسيس": "gurulearn.Machine_Learning.MLModelAnalysis",
    "جوروليرن_ماتشين_ليرنينج_ML_موديل_اناليسيس_بريديكت": "gurulearn.Machine_Learning.MLModelAnalysis.predict",
    "جوروليرن_ماتشين_ليرنينج_ML_موديل_اناليسيس_بلوت_فيتور_يمبورتانك": "gurulearn.Machine_Learning.MLModelAnalysis.plot_feature_importance",
    "جوروليرن_ماتشين_ليرنينج_ML_موديل_اناليسيس_ترين_اند_يفالوات": "gurulearn.Machine_Learning.MLModelAnalysis.train_and_evaluate",
    "جوروليرن_ماتشين_ليرنينج_ML_موديل_اناليسيس_حمّل_موديل": "gurulearn.Machine_Learning.MLModelAnalysis.load_model",
    "جوروليرن_ماتشين_ليرنينج_ML_موديل_اناليسيس_كومبار_موديلس": "gurulearn.Machine_Learning.MLModelAnalysis.compare_models",
    "جوروليرن_ماتشين_ليرنينج_موديل_ميتريكس": "gurulearn.Machine_Learning.ModelMetrics",
    "جوروليرن_ماتشين_ليرنينج_موديل_ميتريكس_إلى_قاموس": "gurulearn.Machine_Learning.ModelMetrics.to_dict",
    "جوروليرن_ماتشين_ليرنينج_موديل_نتيجة": "gurulearn.Machine_Learning.ModelResult",
    "جوروليرن_وكر_اوجمينت_اوجمينت_نتيجة": "gurulearn.ocr.augment.AugmentResult",
    "جوروليرن_وكر_اوجمينت_شوفل_اوجمينت": "gurulearn.ocr.augment.shuffle_augment",
    "جوروليرن_وكر_بيانات_حمّل_كلاس_ناميس": "gurulearn.ocr.data.load_class_names",
    "جوروليرن_وكر_بيانات_ريبالانك_سبليتس": "gurulearn.ocr.data.rebalance_splits",
    "جوروليرن_وكر_بيانات_ريبالانك_نتيجة": "gurulearn.ocr.data.RebalanceResult",
    "جوروليرن_وكر_بيانات_قسّم_داتاسيتس": "gurulearn.ocr.data.split_datasets",
    "جوروليرن_وكر_بيانات_قسّم_نتيجة": "gurulearn.ocr.data.SplitResult",
    "جوروليرن_وكر_بيانات_ميرج_داتاسيتس": "gurulearn.ocr.data.merge_datasets",
    "جوروليرن_وكر_بيانات_ميرج_نتيجة": "gurulearn.ocr.data.MergeResult",
    "جوروليرن_وكر_بيبيلين_OCR_بيبيلين": "gurulearn.ocr.pipeline.OCRPipeline",
    "جوروليرن_وكر_بيبيلين_OCR_بيبيلين_جلب_بريديكتور": "gurulearn.ocr.pipeline.OCRPipeline.get_predictor",
    "جوروليرن_وكر_بيبيلين_OCR_بيبيلين_ستيب_اوجمينت": "gurulearn.ocr.pipeline.OCRPipeline.step_augment",
    "جوروليرن_وكر_بيبيلين_OCR_بيبيلين_ستيب_ترين": "gurulearn.ocr.pipeline.OCRPipeline.step_train",
    "جوروليرن_وكر_بيبيلين_OCR_بيبيلين_ستيب_ريبالانك": "gurulearn.ocr.pipeline.OCRPipeline.step_rebalance",
    "جوروليرن_وكر_بيبيلين_OCR_بيبيلين_ستيب_قسّم": "gurulearn.ocr.pipeline.OCRPipeline.step_split",
    "جوروليرن_وكر_بيبيلين_OCR_بيبيلين_ستيب_ميرج": "gurulearn.ocr.pipeline.OCRPipeline.step_merge",
    "جوروليرن_وكر_بيبيلين_OCR_بيبيلين_ستيب_يفالوات": "gurulearn.ocr.pipeline.OCRPipeline.step_evaluate",
    "جوروليرن_وكر_بيبيلين_OCR_بيبيلين_شغّل_كل": "gurulearn.ocr.pipeline.OCRPipeline.run_all",
    "جوروليرن_وكر_بيبيلين_بيبيلين_نتيجة": "gurulearn.ocr.pipeline.PipelineResult",
    "جوروليرن_وكر_موديل_OCR_ترينير": "gurulearn.ocr.model.OCRTrainer",
    "جوروليرن_وكر_موديل_OCR_ترينير_بلوت_ريسولتس": "gurulearn.ocr.model.OCRTrainer.plot_results",
    "جوروليرن_وكر_موديل_OCR_ترينير_ترين": "gurulearn.ocr.model.OCRTrainer.train",
    "جوروليرن_وكر_موديل_OCR_ترينير_يفالوات": "gurulearn.ocr.model.OCRTrainer.evaluate",
    "جوروليرن_وكر_موديل_OCR_داتاسيت": "gurulearn.ocr.model.OCRDataset",
    "جوروليرن_وكر_موديل_VGG_OCR": "gurulearn.ocr.model.VGG_OCR",
    "جوروليرن_وكر_موديل_ترين_هيستوري": "gurulearn.ocr.model.TrainHistory",
    "جوروليرن_وكر_موديل_جريدي_ديكود": "gurulearn.ocr.model.greedy_decode",
    "جوروليرن_وكر_موديل_حمّل_جوروكر": "gurulearn.ocr.model.load_guruocr",
    "جوروليرن_وكر_موديل_ساف_جوروكر": "gurulearn.ocr.model.save_guruocr",
    "جوروليرن_وكر_موديل_وكر_كولات_فن": "gurulearn.ocr.model.ocr_collate_fn",
    "جوروليرن_وكر_موديل_ويغتيد_CTC_لوس": "gurulearn.ocr.model.WeightedCTCLoss",
    "جوروليرن_وكر_موديل_يفال_نتيجة": "gurulearn.ocr.model.EvalResult",
    "جوروليرن_وكر_ينفيرينك_OCR_بريديكتور": "gurulearn.ocr.inference.OCRPredictor",
    "جوروليرن_وكر_ينفيرينك_OCR_بريديكتور_بريديكت": "gurulearn.ocr.inference.OCRPredictor.predict",
    "جوروليرن_وكر_ينفيرينك_OCR_بريديكتور_بريديكت_باتش": "gurulearn.ocr.inference.OCRPredictor.predict_batch",
    "جوروليرن_وكر_ينفيرينك_OCR_بريديكتور_فيسواليز": "gurulearn.ocr.inference.OCRPredictor.visualize",
    "جوروليرن_وكر_ينفيرينك_بريديكتيون_نتيجة": "gurulearn.ocr.inference.PredictionResult",
    "جوروليرن_يماج_كلاسيفيكاتيون_بريديكتيون_نتيجة": "gurulearn.Image_Classification.PredictionResult",
    "جوروليرن_يماج_كلاسيفيكاتيون_ترينينج_هيستوري": "gurulearn.Image_Classification.TrainingHistory",
    "جوروليرن_يماج_كلاسيفيكاتيون_يماج_داتاسيت": "gurulearn.Image_Classification.ImageDataset",
    "جوروليرن_يماج_كلاسيفيكاتيون_يماج_كلاسيفير": "gurulearn.Image_Classification.ImageClassifier",
    "جوروليرن_يماج_كلاسيفيكاتيون_يماج_كلاسيفير_بريديكت": "gurulearn.Image_Classification.ImageClassifier.predict",
    "جوروليرن_يماج_كلاسيفيكاتيون_يماج_كلاسيفير_ترين": "gurulearn.Image_Classification.ImageClassifier.train",
    "جوروليرن_يماج_كلاسيفيكاتيون_يماج_كلاسيفير_حمّل": "gurulearn.Image_Classification.ImageClassifier.load",
    "جوروليرن_يماج_كلاسيفيكاتيون_يماج_كلاسيفير_ساف_موديل": "gurulearn.Image_Classification.ImageClassifier.save_model",
    "جوروليرن_يماج_كلاسيفيكاتيون_يماج_كلاسيفير_يكسبورت_ونكس": "gurulearn.Image_Classification.ImageClassifier.export_onnx",
    "جوروليرن_ينسور_تشيك_ديبيندينسي": "gurulearn.ensure.check_dependency",
    "جوروليرن_ينسور_ديبيندينسي_ستاتوس": "gurulearn.ensure.DependencyStatus",
    "جوروليرن_ينسور_ينسور_ديبيندينسيس": "gurulearn.ensure.ensure_dependencies",
}

GURULEARN_CONSTS = {
    "جوروليرن_TYPE_تشيكينج": "gurulearn.TYPE_CHECKING",
    "جوروليرن_ماتشين_ليرنينج_HAS_كسجبوست": "gurulearn.Machine_Learning.HAS_XGBOOST",
    "جوروليرن_ماتشين_ليرنينج_HAS_ليغتجبم": "gurulearn.Machine_Learning.HAS_LIGHTGBM",
    "جوروليرن_وكر_TYPE_تشيكينج": "gurulearn.ocr.TYPE_CHECKING",
}

IMPORT_MODULES = ['gurulearn', 'gurulearn.ChatFlow', 'gurulearn.CtScan', 'gurulearn.Image_Classification', 'gurulearn.Machine_Learning', 'gurulearn.ensure', 'gurulearn.ocr', 'gurulearn.ocr.augment', 'gurulearn.ocr.data', 'gurulearn.ocr.inference', 'gurulearn.ocr.model', 'gurulearn.ocr.pipeline']
IMPORT_CHECK = r"(?<![\w.])(?:gurulearn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GURULEARN_HELP = [
    "# gurulearn - مكتبة gurulearn للغة APL",
]

_GURULEARN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gurulearn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GURULEARN_CONSTS:
        return GURULEARN_CONSTS[word]
    if word in GURULEARN_FUNCS:
        return GURULEARN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GURULEARN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GURULEARN_TOKEN.sub(_gurulearn_replace, text)
