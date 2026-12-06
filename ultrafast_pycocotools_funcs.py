"""مولّد تلقائياً — مكتبة ultrafast_pycocotools لـ APL.

مكتبة ultrafast_pycocotools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ultrafast_pycocotools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ULTRAFAST_PYCOCOTOOLS_FUNCS = {
    "ولترافاست_بيكوكوتولس_كوكو_COCO": "ultrafast_pycocotools.coco.COCO",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_إنشاء_فهرس": "ultrafast_pycocotools.coco.COCO.createIndex",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_ان_إلى_RLE": "ultrafast_pycocotools.coco.COCO.annToRLE",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_ان_إلى_ماسك": "ultrafast_pycocotools.coco.COCO.annToMask",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_جلب_ان_يدس": "ultrafast_pycocotools.coco.COCO.getAnnIds",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_جلب_ان_يدس_2": "ultrafast_pycocotools.coco.COCO.get_ann_ids",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_جلب_كات_يدس": "ultrafast_pycocotools.coco.COCO.getCatIds",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_جلب_كات_يدس_2": "ultrafast_pycocotools.coco.COCO.get_cat_ids",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_جلب_يمج_يدس": "ultrafast_pycocotools.coco.COCO.getImgIds",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_جلب_يمج_يدس_2": "ultrafast_pycocotools.coco.COCO.get_img_ids",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_حمّل_انس": "ultrafast_pycocotools.coco.COCO.loadAnns",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_حمّل_انس_2": "ultrafast_pycocotools.coco.COCO.load_anns",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_حمّل_ريس": "ultrafast_pycocotools.coco.COCO.loadRes",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_حمّل_ريس_2": "ultrafast_pycocotools.coco.COCO.load_res",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_حمّل_كاتس": "ultrafast_pycocotools.coco.COCO.loadCats",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_حمّل_كاتس_2": "ultrafast_pycocotools.coco.COCO.load_cats",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_حمّل_نومبي_انوتاتيونس": "ultrafast_pycocotools.coco.COCO.loadNumpyAnnotations",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_حمّل_يمجس": "ultrafast_pycocotools.coco.COCO.loadImgs",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_حمّل_يمجس_2": "ultrafast_pycocotools.coco.COCO.load_imgs",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_دونلود": "ultrafast_pycocotools.coco.COCO.download",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_شو_انس": "ultrafast_pycocotools.coco.COCO.showAnns",
    "ولترافاست_بيكوكوتولس_كوكو_COCO_معلومات": "ultrafast_pycocotools.coco.COCO.info",
    "ولترافاست_بيكوكوتولس_كوكو_حمّل_جسون": "ultrafast_pycocotools.coco.load_json",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال": "ultrafast_pycocotools.cocoeval.COCOeval",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_بر_كورف": "ultrafast_pycocotools.cocoeval.COCOeval.pr_curve",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_بير_كاتيجوري_إحصاءات": "ultrafast_pycocotools.cocoeval.COCOeval.per_category_stats",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_بير_ينستانك": "ultrafast_pycocotools.cocoeval.COCOeval.per_instance",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_ديتيكتيون_ميتريكس": "ultrafast_pycocotools.cocoeval.COCOeval.detection_metrics",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_راكم": "ultrafast_pycocotools.cocoeval.COCOeval.accumulate",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_سوماريز": "ultrafast_pycocotools.cocoeval.COCOeval.summarize",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_شغّل": "ultrafast_pycocotools.cocoeval.COCOeval.run",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_كومبوت_وكس": "ultrafast_pycocotools.cocoeval.COCOeval.computeOks",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_كومبوت_يو_U": "ultrafast_pycocotools.cocoeval.COCOeval.computeIoU",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_كونفوسيون_ماتريكس": "ultrafast_pycocotools.cocoeval.COCOeval.confusion_matrix",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_متوسط_ياو": "ultrafast_pycocotools.cocoeval.COCOeval.mean_iou",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_مطابقات": "ultrafast_pycocotools.cocoeval.COCOeval.matches",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_يفالوات": "ultrafast_pycocotools.cocoeval.COCOeval.evaluate",
    "ولترافاست_بيكوكوتولس_كوكويفال_COC_ويفال_يفالوات_يمج": "ultrafast_pycocotools.cocoeval.COCOeval.evaluateImg",
    "ولترافاست_بيكوكوتولس_كوكويفال_بارامس": "ultrafast_pycocotools.cocoeval.Params",
    "ولترافاست_بيكوكوتولس_كوكويفال_بارامس_ضبط_ديت_بارامس": "ultrafast_pycocotools.cocoeval.Params.setDetParams",
    "ولترافاست_بيكوكوتولس_كوكويفال_بارامس_ضبط_كب_بارامس": "ultrafast_pycocotools.cocoeval.Params.setKpParams",
    "ولترافاست_بيكوكوتولس_ماسك_إلى_باونداري": "ultrafast_pycocotools.mask.toBoundary",
    "ولترافاست_بيكوكوتولس_ماسك_إلى_بوكس": "ultrafast_pycocotools.mask.toBbox",
    "ولترافاست_بيكوكوتولس_ماسك_اري": "ultrafast_pycocotools.mask.area",
    "ولترافاست_بيكوكوتولس_ماسك_ديكود": "ultrafast_pycocotools.mask.decode",
    "ولترافاست_بيكوكوتولس_ماسك_ينكود": "ultrafast_pycocotools.mask.encode",
    "ولترافاست_بيكوكوتولس_ميتريكس_ديتيكتيون_ميتريكس": "ultrafast_pycocotools.metrics.DetectionMetrics",
    "ولترافاست_بيكوكوتولس_ميتريكس_ديتيكتيون_ميتريكس_2": "ultrafast_pycocotools.metrics.detection_metrics",
    "ولترافاست_بيكوكوتولس_ميتريكس_ديتيكتيون_ميتريكس_حدّث": "ultrafast_pycocotools.metrics.DetectionMetrics.update",
    "ولترافاست_بيكوكوتولس_ميتريكس_ديتيكتيون_ميتريكس_حدّث_كوكو": "ultrafast_pycocotools.metrics.DetectionMetrics.update_coco",
    "ولترافاست_بيكوكوتولس_ميتريكس_ديتيكتيون_ميتريكس_ريسيت": "ultrafast_pycocotools.metrics.DetectionMetrics.reset",
    "ولترافاست_بيكوكوتولس_ميتريكس_ديتيكتيون_ميتريكس_كومبوت": "ultrafast_pycocotools.metrics.DetectionMetrics.compute",
    "ولترافاست_بيكوكوتولس_ينتيجراتيونس_رفديتر_وس_ولترافاست": "ultrafast_pycocotools.integrations.rfdetr.use_ultrafast",
    "ولترافاست_بيكوكوتولس_ينيت_اس_بيكوكوتولس": "ultrafast_pycocotools.init_as_pycocotools",
}

ULTRAFAST_PYCOCOTOOLS_CONSTS = {
    "ولترافاست_بيكوكوتولس_كوكو_بيثون_فيرسيون": "ultrafast_pycocotools.coco.PYTHON_VERSION",
}

IMPORT_MODULES = ['ultrafast_pycocotools', 'ultrafast_pycocotools.coco', 'ultrafast_pycocotools.cocoeval', 'ultrafast_pycocotools.integrations.rfdetr', 'ultrafast_pycocotools.mask', 'ultrafast_pycocotools.metrics']
IMPORT_CHECK = r"(?<![\w.])(?:ultrafast_pycocotools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ULTRAFAST_PYCOCOTOOLS_HELP = [
    "# ultrafast_pycocotools - مكتبة ultrafast_pycocotools للغة APL",
]

_ULTRAFAST_PYCOCOTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ultrafast_pycocotools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ULTRAFAST_PYCOCOTOOLS_CONSTS:
        return ULTRAFAST_PYCOCOTOOLS_CONSTS[word]
    if word in ULTRAFAST_PYCOCOTOOLS_FUNCS:
        return ULTRAFAST_PYCOCOTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ULTRAFAST_PYCOCOTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ULTRAFAST_PYCOCOTOOLS_TOKEN.sub(_ultrafast_pycocotools_replace, text)
