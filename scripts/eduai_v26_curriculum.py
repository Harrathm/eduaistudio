#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EDUAI Motion Studio v2.6 — U8 مكتبة المنهاج (Curriculum Library).

يحوّل محتوى الكتاب المدرسي SVT 4ème Sciences expérimentales (CNP 2010)
إلى عناصر قابلة لإعادة الاستخدام: ملف لكل فصل من الفصول الـ15 + خريطة
البرنامج + مخطط تحقق، تُستهلك مباشرة من قناة الإنتاج (lesson.json).

الناتج:
    library/schemas/chapter.schema.json
    library/curriculum/programme-4scs.json
    library/curriculum/chapters/t*-c*.json (15 ملفاً)
    library/curriculum/README.md

Usage:
    python scripts/eduai_v26_curriculum.py          # يولّد كل شيء
    python scripts/eduai_v26_curriculum.py --dry-run
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CUR = ROOT / "library" / "curriculum"
CHAPTERS_DIR = CUR / "chapters"
HARVEST = "2026-12-02"
BOOK = "Manuel scolaire SVT 4ème année secondaire — Sciences expérimentales, CNP Tunisie 2010"

BOOK_SRC = {"title": BOOK, "publisher": "Centre National Pédagogique (Tunisie)"}

# ------------------------------------------------------------------ schéma

CHAPTER_SCHEMA = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "$id": "eduai/library/chapter",
    "$comment": "EDUAI Motion Studio v2.6 — U8 Curriculum Library. ملف فصل من "
                "الكتاب المدرسي محوّلاً إلى عناصر قابلة لإعادة الاستخدام. "
                "التحقق: python scripts/curriculum.py validate",
    "title": "EDUAI Curriculum Chapter",
    "type": "object",
    "required": ["$schema", "id", "lessonId", "slug", "theme", "chapter", "title",
                 "durationTargetSec", "objectives", "questions", "prerequisites",
                 "keyTerms", "concepts", "facts", "sections", "scenePlan", "quiz",
                 "assets", "misconceptions"],
    "additionalProperties": False,
    "properties": {
        "$schema": {"type": "string"},
        "id": {"type": "string", "pattern": "^t[1-5]-c[0-9]+(-[a-z0-9-]+)?$"},
        "lessonId": {"type": "string", "pattern": "^SVT4SE-[A-Z0-9-]+$"},
        "slug": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)+$"},
        "theme": {
            "type": "object", "required": ["id", "title"], "additionalProperties": False,
            "properties": {
                "id": {"type": "string", "pattern": "^t[1-5]$"},
                "title": {"$ref": "#/definitions/bilingual"},
            },
        },
        "chapter": {
            "type": "object", "required": ["number", "pages"], "additionalProperties": False,
            "properties": {
                "number": {"type": "integer", "minimum": 0},
                "pages": {
                    "type": "object", "required": ["start", "end"],
                    "additionalProperties": False,
                    "properties": {"start": {"type": "integer"},
                                   "end": {"type": "integer"}},
                },
            },
        },
        "title": {"$ref": "#/definitions/bilingual"},
        "durationTargetSec": {"type": "integer", "minimum": 180, "maximum": 900},
        "objectives": {"type": "array", "minItems": 2, "items": {"type": "string"}},
        "questions": {"type": "array", "items": {"type": "string"}},
        "prerequisites": {"type": "array", "items": {"type": "string"}},
        "keyTerms": {
            "type": "array", "minItems": 3,
            "items": {
                "type": "object", "required": ["ar", "fr", "definition"],
                "additionalProperties": False,
                "properties": {
                    "ar": {"type": "string", "minLength": 2},
                    "fr": {"type": "string", "minLength": 2},
                    "definition": {"type": "string", "minLength": 10},
                },
            },
        },
        "concepts": {
            "type": "array", "minItems": 2,
            "items": {
                "type": "object",
                "required": ["name", "type", "visualMetaphor", "engineSuggestion", "domain"],
                "additionalProperties": False,
                "properties": {
                    "name": {"type": "string"},
                    "type": {"type": "string",
                             "enum": ["structure", "process", "mechanism", "regulation",
                                      "data", "reasoning"]},
                    "visualMetaphor": {"type": "string"},
                    "engineSuggestion": {"type": "string",
                                         "enum": ["blender", "remotion", "manim", "hybrid"]},
                    "domain": {"type": "string"},
                    "assets": {"type": "array", "items": {"type": "string"}},
                },
            },
        },
        "facts": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["id", "statementAr", "source", "confidence"],
                "additionalProperties": False,
                "properties": {
                    "id": {"type": "string", "pattern": "^F[0-9]{2}$"},
                    "value": {"type": ["string", "null"]},
                    "unit": {"type": ["string", "null"]},
                    "statementAr": {"type": "string", "minLength": 10},
                    "source": {"type": "string"},
                    "confidence": {"type": "string", "enum": ["high", "medium"]},
                },
            },
        },
        "sections": {
            "type": "array", "minItems": 2,
            "items": {
                "type": "object", "required": ["heading", "summary", "relatedConcepts"],
                "additionalProperties": False,
                "properties": {
                    "heading": {"type": "string"},
                    "summary": {"type": "string", "minLength": 20},
                    "relatedConcepts": {"type": "array", "items": {"type": "string"}},
                },
            },
        },
        "scenePlan": {
            "type": "array", "minItems": 5,
            "items": {
                "type": "object",
                "required": ["id", "title", "type", "engine", "durationSec",
                             "visualDescription", "assets"],
                "additionalProperties": False,
                "properties": {
                    "id": {"type": "string", "pattern": "^S[0-9]{2}$"},
                    "title": {"type": "string"},
                    "type": {"type": "string",
                             "enum": ["intro", "structure", "process", "mechanism",
                                      "regulation", "data", "application", "recap", "outro"]},
                    "engine": {"type": "string", "enum": ["blender", "remotion", "hybrid"]},
                    "durationSec": {"type": "number", "minimum": 6, "maximum": 90},
                    "visualDescription": {"type": "string", "minLength": 20},
                    "animationNotes": {"type": "string"},
                    "assets": {"type": "array", "items": {"type": "string"}},
                },
            },
        },
        "quiz": {
            "type": "array", "minItems": 2,
            "items": {
                "type": "object",
                "required": ["question", "options", "answer", "explanation"],
                "additionalProperties": False,
                "properties": {
                    "question": {"type": "string", "minLength": 10},
                    "options": {"type": "array", "minItems": 3, "maxItems": 5,
                                "items": {"type": "string"}},
                    "answer": {"type": "integer", "minimum": 0},
                    "explanation": {"type": "string", "minLength": 10},
                },
            },
        },
        "assets": {
            "type": "object", "required": ["recommended"], "additionalProperties": False,
            "properties": {
                "recommended": {"type": "array", "items": {"type": "string"}},
                "gaps": {"type": "array", "items": {"type": "string"}},
            },
        },
        "misconceptions": {
            "type": "array", "minItems": 2,
            "items": {
                "type": "object", "required": ["wrong", "correct"],
                "additionalProperties": False,
                "properties": {
                    "wrong": {"type": "string", "minLength": 5},
                    "correct": {"type": "string", "minLength": 5},
                },
            },
        },
        "references": {"type": "array", "items": {"type": "string"}},
    },
    "definitions": {
        "bilingual": {
            "type": "object", "required": ["fr", "ar"], "additionalProperties": False,
            "properties": {"fr": {"type": "string", "minLength": 3},
                           "ar": {"type": "string", "minLength": 3}},
        },
    },
}


# ------------------------------------------------------------ helpers data

def K(ar, fr, definition):
    return {"ar": ar, "fr": fr, "definition": definition}


def C(name, ctype, metaphor, engine, domain, assets=()):
    return {"name": name, "type": ctype, "visualMetaphor": metaphor,
            "engineSuggestion": engine, "domain": domain, "assets": list(assets)}


def F(fid, statement, value=None, unit=None, confidence="high"):
    return {"id": fid, "value": value, "unit": unit, "statementAr": statement,
            "source": BOOK_SRC["title"], "confidence": confidence}


def SEC(heading, summary, concepts=()):
    return {"heading": heading, "summary": summary, "relatedConcepts": list(concepts)}


def S(sid, title, stype, engine, dur, visual, assets, notes=""):
    return {"id": sid, "title": title, "type": stype, "engine": engine,
            "durationSec": dur, "visualDescription": visual,
            "animationNotes": notes, "assets": list(assets)}


def M(wrong, correct):
    return {"wrong": wrong, "correct": correct}


def Q(question, options, answer, explanation):
    return {"question": question, "options": options, "answer": answer,
            "explanation": explanation}


THEMES = {
    "t1": ("Reproduction humaine et santé", "التكاثر البشري والصحة"),
    "t2": ("La génétique", "علم الوراثة"),
    "t3": ("L'évolution biologique", "التطور الحيوي"),
    "t4": ("Neurophysiologie", "الفيزيولوجيا العصبية"),
    "t5": ("L'immunité", "المناعة"),
}

# ================================================================ THÈME 1

T1 = []

# ---- T1-C1 : fonction reproductrice chez l'homme (déjà couverte par l'exemple livré)
T1.append({
    "id": "t1-c1-fonction-reproductrice-homme",
    "lessonId": "SVT4SE-REPRO-HOMME",
    "slug": "fonction-reproductrice-homme",
    "theme": {"id": "t1", "title": {"fr": THEMES["t1"][0], "ar": THEMES["t1"][1]}},
    "chapter": {"number": 1, "pages": {"start": 6, "end": 25}},
    "title": {"fr": "La fonction reproductrice chez l'homme",
              "ar": "الوظيفة التناسلية عند الرجل"},
    "durationTargetSec": 420,
    "objectives": [
        "Identifier les structures et les fonctions du testicule",
        "Décrire la spermatogenèse",
        "Expliquer l'origine des caractères sexuels secondaires",
        "Expliquer le mécanisme de régulation du fonctionnement de l'appareil génital mâle",
    ],
    "questions": [
        "Où et comment se forme le sperme ? De quoi est-il formé ?",
        "Quelle est l'origine des caractères sexuels secondaires ?",
        "Le fonctionnement de l'appareil génital mâle est-il soumis à un contrôle ?",
    ],
    "prerequisites": [
        "La méiose : deux divisions (réductionnelle et équationnelle)",
        "Notion d'hormone et de glande endocrine (réception par cellules cibles)",
    ],
    "keyTerms": [
        K("الخصية", "Testicule", "غدة تناسلية ذكرية مزدوجة: وظيفة خارجية الإفراز (إنتاج النطاف) وداخلية الإفراز (التستوستيرون عبر خلايا لايديغ)"),
        K("النطاف", "Spermatozoïdes", "خلايا جنسية ذكرية مُطفّرة (n=23): رأس بأكروزوم + قطعة وسطى بمتقدرات + سوط"),
        K("التكوّن النطفي", "Spermatogenèse", "تعاقب: تكاثر بالانقسام المتساوي → نمو → نضج بالانقسام الاختزالي → تمايز (74 يوماً)"),
        K("خلايا سيرتولي", "Cellules de Sertoli", "خلايا جدرية داعمة غذائية تفرز ABP (بروتين رابط للتستوستيرون) والإنهيبين"),
        K("التستوستيرون", "Testostérone", "هرمون جنسي ذكوري تفرزه خلايا لايديغ: يحدد الصفات الجنسية الأولية والثانوية ويحفز التكوّن النطفي"),
        K("الجونادوستيمولينات", "Gonadostimulines (FSH/LH)", "هرمونات النخامية: FSH تحفز التكوّن النطفي عبر سيرتولي وLH تحفز إفراز التستوستيرون عبر لايديغ"),
        K("GnRH", "GnRH (gonadolibérine)", "نيوروهورمون يفرزه الوطاء بنبضات كل 90 دقيقة ويحفز النخامية على إفراز LH وFSH"),
        K("الرجوع السالب", "Rétrocontrôle négatif", "ارتفاع التستوستيرون يكبح المحور الوطائي-النخامي فينخفض الإفراز ثم يستقر التوازن"),
    ],
    "concepts": [
        C("بنية الجهاز التناسلي الرجالي", "structure", "مخطط تشريحي تبادلي التسميات مع سهم مسار النطاف", "remotion", "anatomy",
          ["svt-humain-vue-appareil-masculin"]),
        C("البنية النسيجية للخصية", "structure", "مقطع ثلاثي الأبعاد: أنابيب ملتفة وخلايا لايديغ متوهجة بينها", "blender", "anatomy",
          ["svt-humain-testicule"]),
        C("التكوّن النطفي", "process", "تعاقب الخلايا الجنسية من المحيط نحو التجويف مع نموّ نطيفة مكتملة", "blender", "genetics",
          ["svt-cellule-meiose"]),
        C("التنظيم الهرموني", "regulation", "محور ثلاثي العقد: وطاء ← نخامية ← خصية مع جسيمات هرمونية متحركة ورجوع سالب", "blender", "hormone",
          ["svt-humain-testicule"]),
    ],
    "facts": [
        F("F01", "يحتوي المليلتر من المني على 100 إلى 180 مليون نطفة", "100-180", "مليون/مل"),
        F("F02", "يستغرق التكوّن النطفي عند الرجل 74 يوماً", "74", "يوماً"),
        F("F03", "يستقر معدل التستوستيرون عند البالغ حوالي 700 نانوغرام لكل 100 مل بلازما", "700", "ng/100ml"),
        F("F04", "يُفرز GnRH بنبضات تتكرر كل 90 دقيقة تقريباً", "90", "دقيقة"),
        F("F05", "تبدأ البلوغ عند الذكر حوالي 12-13 سنة", "12-13", "سنة"),
    ],
    "sections": [
        SEC("البلوغ والصفات الجنسية", "تفعيل المحور الوطائي-النخامي-الخصوي عند البلوغ: التستوستيرون يحدد الصفات الأولية والثانوية ويستمر في الحفاظ عليها", ["التنظيم الهرموني"]),
        SEC("بنية الجهاز التناسلي الرجالي", "غددتان (الخصيتان) + طرق منوية (بربخ، أسهر، إحليل) + غدد ملحقة (حويصلات، بروستات، كاوبر) + عضو التزاوج", ["بنية الجهاز التناسلي الرجالي"]),
        SEC("الخصية غدة مزدوجة الوظيفة", "وظيفة خارجية الإفراز في الأنابيب المنوية (النطاف) وداخلية الإفراز في النسيج البيني (التستوستيرون) — التجارب: الإخصاء والطعم والحقن", ["البنية النسيجية للخصية"]),
        SEC("التكوّن النطفي", "أربع مراحل: تكاثر، نمو، نضج (انقسام اختزالي: خفض 2n←n)، تمايز — خلايا سيرتولي داعمة ومغذية", ["التكوّن النطفي"]),
        SEC("تنظيم الوظيفة الخصوية", "GnRH بنبضات ← LH/FSH ← الخصية؛ التستوستيرون والإنهيبين يمارسان رجوعاً سالباً على المحور", ["التنظيم الهرموني"]),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: 100 مليون نطفة يومياً", "intro", "remotion", 12,
          "خلفية المختبر، عنوان الدرس يهبط، ثم عدّاد متصاعد يتوقف عند 100 مليون مع أيقونة نطفة نابضة",
          [], "AnimatedTitle ثم CounterStat؛ تلاشي نظيف"),
        S("S02", "بنية الجهاز التناسلي", "structure", "remotion", 55,
          "مخطط تشريحي تُرسم تسمياته تباعاً من الأعلى للأسفل مع سهم مسار النطاف حتى الفتحة البولية التناسلية",
          ["svt-humain-vue-appareil-masculin"], "RevealIt متتابع كل 4 إطارات؛ سهم متحرك يرافق التعليق"),
        S("S03", "الخصية من الداخل", "structure", "blender", 60,
          "مقطع ثلاثي الأبعاد: محفظة شفافة تحتضن أنابيب منوية ملتفة وخلايا لايديغ متوهجة كهرمانياً بينها",
          ["svt-humain-testicule"], "دوران بطيء 360°؛ توهج لايديغ يشتد عند ذكر وظيفتها الإفرازية"),
        S("S04", "رحلة التكوّن النطفي", "process", "blender", 75,
          "جدار الأنبوب المنوي: من المحيط (خلايا أم) نحو التجويف تتعاقب الأطوار حتى تنطلق النطافة في التجويف",
          ["svt-cellule-meiose", "svt-humain-testicule"], "كاميرا تدور داخل الأنبوب؛ لافتات مراحل تظهر فوق كل صف خلوي"),
        S("S05", "بنية النطفة ووظيفتها", "structure", "blender", 40,
          "نطفة عملاقة: أكروزوم متوهج، نواة، قطعة وسطى بحلزون متقدرات، سوط يتموج",
          [], "بنّاء U1 build_spermatozoon مباشرة من المشهد؛ موجة سوطية بمعادلة جيبية"),
        S("S06", "المحور الهرموني", "regulation", "blender", 70,
          "محور وطاء-نخامية-خصية بثلاث عقد متوهجة وجسيمات هرمونية تسري في المجرى الدموي",
          ["svt-humain-testicule"], "نبضات GnRH كل 90 دقيقة تظهر كومضات؛ رجوع سالب بسهم أحمر يعود للأعلى"),
        S("S07", "تطبيق باك: تحليل تجارب الإخصاء", "application", "remotion", 45,
          "لوح تجارب: إخصاء ← ضمور؛ طعم خصية ← استرجاع الصفات؛ حقن تستوستيرون ← استرجاع دون خصوبة",
          [], "ComparisonSplit بين حالتين مع خلاصة الرجوع السالب"),
        S("S08", "خلاصة وترقيم", "recap", "remotion", 28,
          "خريطة ذهنية للفصل: بنية ← تكوّن نطفي ← تنظيم، مع دعوة للاشتراك",
          [], "KineticText للنقاط الثلاث؛ شاشة ختام بالهوية"),
    ],
    "quiz": [
        Q("أين تجري آخر مراحل تكوين النطاف (النضج والتمايز)؟",
          ["في الأنابيب المنوية داخل الخصية", "في البربخ حيث تكتمل النضج والتخزين", "في الحويصلة المنوية", "في البروستات"],
          1, "الأنابيب تنتج النطائف غير الناضجة؛ البربخ مكان العبور والنضج والتخزين كما يظهر في بنية الجهاز التناسلي."),
        Q("ماذا نستنتج من ارتفاع FSH وLH بعد الإخصاء مباشرة؟",
          ["أن الخصية تفرز هرمونات محفزة للنخامية", "وجود رجوع سالب: غياب التستوستيرون يرفع إفراز النخامية", "أن الوطاء توقف إفراز GnRH", "أن الإخصاء لا يؤثر في المحور"],
          1, "الإخصاء يرفع الجونادوستيمولينات لأن رجوع التستوستيرون السالب قد زال — وهذا دليل الرجوع السالب."),
        Q("الخلايا القنوية غير القادرة على الانقسام في جدار الأنبوب المنوي هي:",
          ["الخلايا الأم (spermatogonies)", "العسرات المنوية I", "العسرات المنوية II والنطائف", "خلايا سيرتولي"],
          3, "خلايا سيرتولي خلايا داعمة غذائية لا تنقسم؛ الخلايا الجنسية وحدها تتعاقب انقسامياً."),
    ],
    "assets": {
        "recommended": ["svt-humain-vue-appareil-masculin", "svt-humain-testicule",
                        "svt-humain-epididyme", "svt-humain-glandes-annexes",
                        "svt-humain-voies-spermatiques", "svt-cellule-meiose"],
        "gaps": [],
    },
    "misconceptions": [
        M("خلط البربخ بالخصية", "البربخ أنبوب عبور ونضج لا مصنع للنطاف — الإنتاج في الأنابيب المنوية"),
        M("الظن أن التستوستيرون يُفرز في الأنابيب", "بل في خلايا لايديغ البينية"),
        M("الظن أن الانقسام الاختزالي يحدث كله دفعة واحدة", "بل مرحلتان متمايزتان"),
    ],
    "references": [
        BOOK,
        "Dossier livré: examples/fonction-reproductrice-homme (lesson.json + storyboard.json)",
    ],
})

# ---- T1-C2 : fonction reproductrice chez la femme
T1.append({
    "id": "t1-c2-fonction-reproductrice-femme",
    "lessonId": "SVT4SE-REPRO-FEMME",
    "slug": "fonction-reproductrice-femme",
    "theme": {"id": "t1", "title": {"fr": THEMES["t1"][0], "ar": THEMES["t1"][1]}},
    "chapter": {"number": 2, "pages": {"start": 26, "end": 56}},
    "title": {"fr": "La fonction reproductrice chez la femme",
              "ar": "الوظيفة التناسلية عند المرأة"},
    "durationTargetSec": 480,
    "objectives": [
        "Reconnaître l'organisation de l'appareil reproducteur de la femme",
        "Reconnaître les caractéristiques cytologiques du gamète femelle",
        "Expliquer la formation de l'ovule (ovogenèse)",
        "Décrire le cycle sexuel chez la femme",
        "Expliquer le mécanisme de régulation du cycle sexuel",
    ],
    "questions": [
        "Comment fonctionne l'appareil génital de la femme ?",
        "Comment se fait la formation des gamètes femelles ?",
        "Quelle est l'origine de la menstruation ?",
        "Quels mécanismes assurent la régulation cyclique de l'appareil génital ?",
    ],
    "prerequisites": [
        "المحور الهرموني الوطاء-النخامي (من الفصل الأول)",
        "الانقسام الاختزالي وتشكيل الأمشاج",
    ],
    "keyTerms": [
        K("الجريب", "Follicule ovarien", "بنية مبيضية من خلايا جريبية تحتضن بييضة: من جريب ابتدائي إلى جريب دي غراف الناضج"),
        K("الإباضة", "Ovulation", "انفجار الجريب الناضج منتصف الدورة (اليوم 14) وتحرر بييضة II محاطة بالمنطقة الشفافة والتاج الإشعاعي"),
        K("بييضة II", "Ovocyte II", "الخلية الجنسية الأنثوية المحررة عند الإباضة: متوقفة في الطور الثاني للاختزالي (n=23) ولا يكتمل انقسامها إلا عند الإلقاح"),
        K("تكوّن الجريبات", "Folliculogenèse", "تعاقب: ابتدائي ← أولي ← ثانوي ← تجويفي ← دي غراف، تحت تأثير FSH"),
        K("الجسم الأصفر", "Corps jaune", "ما تبقى من الجريب بعد الإباضة: يفرز البروجسترون (وأقل من الإستروجينات)؛ يضمر دون إلقاح"),
        K("الدورة الرحمية", "Cycle utérin", "تعاقب بطانة الرحم: طمث ← تكاثر تحت الإستروجينات ← إفراز تحت البروجسترون استعداداً للتعشيش"),
        K("الطرف الأنثوي للانقسام", "Globule polaire", "خلية صغيرة تنتج عن انقسام غير متكافئ للبييضة: الأول قبل الإباضة والثاني بعد الإلقاح"),
        K("سن اليأس", "Ménopause", "توقف الدورات (45-55 سنة) نتيجة استنفاد المخزون الجريبي"),
    ],
    "concepts": [
        C("بنية الجهاز التناسلي الأنثوي", "structure", "نظرة أمامية وجانبية ثلاثية الأبعاد: مبيضان وبوقان مهدبان ورحم كمثري ومهبل", "blender", "anatomy",
          ["svt-humain-appareil-feminin"]),
        C("التكوّن الجريبي", "process", "قشرة مبيض تتعاقب فيها خمس محطات جريبية متزايدة الحجم حتى الإباضة ثم الجسم الأصفر", "blender", "anatomy",
          ["svt-humain-ovaire-coupe", "svt-humain-follicule-de-graaf"]),
        C("بييضة II", "structure", "كرة عملاقة (100 ميكرومتر): سيتوبلازم غني + منطقة شفافة + تاج إشعاعي + كتلة نووية في الطور II", "blender", "cell",
          ["svt-humain-follicule-de-graaf"]),
        C("الدورة الجنسية المزدوجة", "data", "منحنيات LH/FSH/الإستروجينات/البروجسترون فوق شريط بطانة الرحم ومحطات الجريبات على 28 يوماً", "remotion", "hormone",
          ["svt-humain-cycle-sexuel"]),
        C("تنظيم الدورة", "regulation", "رجوع موجب: الإستروجين الذروي يفجّر LH؛ رجوع سالب: البروجسترون يكبح المحور — تذبذب مزدوج", "hybrid", "hormone",
          ["svt-humain-cycle-sexuel"]),
    ],
    "facts": [
        F("F01", "تدوم الدورة الجنسية حوالي 28 يوماً وتحدث الإباضة منتصفها نحو اليوم 14", "28 / 14", "يوماً"),
        F("F02", "قطر البييضة المحررة عند الإباضة حوالي 100 ميكرومتر", "100", "µm"),
        F("F03", "مخزون الجريبات: نحو 7 ملايين أوفيضة جنينية ← مليون عند الولادة ← 40 ألفاً عند البلوغ ← نحو 400 بييضة تُباض طوال الحياة الإنجابية", "7×10⁶ → 400", None),
        F("F04", "تتوقف الدورة عند سن اليأس بين 45 و55 سنة", "45-55", "سنة"),
        F("F05", "يبدأ البلوغ عند الأنثى حوالي 11-12 سنة", "11-12", "سنة"),
    ],
    "sections": [
        SEC("بنية الجهاز التناسلي الأنثوي", "مبيضان (الغددتان) + بوقان ببوق مهدب يستقبل البييضة + رحم بعضلاته وبطانته + مهبل", ["بنية الجهاز التناسلي الأنثوي"]),
        SEC("البييضة II", "خلية كروية كبيرة محاطة بالمنطقة الشفافة والتاج الإشعاعي، نواتها متوقفة في الطور الثاني للاختزالي — تكتمل بتخصيبها فقط", ["بييضة II"]),
        SEC("التكوّن الجريبي وتكوّن البييضات", "من الجريب الابتدائي إلى دي غراف تحت FSH؛ المراحل الأولى قبل الولادة وبتوقفات مميزة (طور أول ثم طور ثانٍ)", ["التكوّن الجريبي"]),
        SEC("الدورة المبيضية والدورة الرحمية", "طور جريبي (إستروجينات ← تكاثر البطانة) ثم طور أصفر (بروجسترون ← إفرازية)؛ دون إلقاح يضمر الجسم الأصفر فينزل الطمث", ["الدورة الجنسية المزدوجة"]),
        SEC("تنظيم الدورة", "محور وطائي-نخامي: FSH يحفز الجريب، ذروة الإستروجينات تُطلق ذروة LH فتحدث الإباضة، ثم البروجسترون يكبح المحور حتى ضمور الجسم الأصفر ودورة جديدة", ["تنظيم الدورة"]),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: 400 بييضة فقط", "intro", "remotion", 12,
          "عدّاد تنازلي هائل من 7 ملايين يتوقف عند 400 مع أيقونة بييضة متوهجة — ندرة الخلية الأنثوية",
          [], "CounterStat تنازلي؛ نقطة تحول درامية عند التوقف"),
        S("S02", "بنية الجهاز التناسلي الأنثوي", "structure", "blender", 55,
          "نموذج ثلاثي الأبعاد: مبيضان لوزيان، بوقان ببوقين مهدبين يحتضنان المبيضين، رحم كمثري بعنق ومهبل، والمثانة شفافة أمامياً",
          ["svt-humain-appareil-feminin"], "دوران كامل؛ تكبير على البوق المهدب أثناء شرح الالتقاط"),
        S("S03", "داخل المبيض: تعاقب الجريبات", "process", "blender", 70,
          "قشرة مبيض تُضاء تباعاً: جريب ابتدائي ← أولي ← ثانوي ← تجويفي ← دي غراف ثم جسم أصفر متوهج",
          ["svt-humain-ovaire-coupe"], "إضاءة متتابعة لكل طور مع لافتته؛ جولة كاميرا بطول القشرة"),
        S("S04", "جريب دي غراف عن قرب", "structure", "blender", 45,
          "مقطع جريب ناضج: أغلفة، حبيبات، جوف مليء بسائل، تلة بيضية تحمل البييضة داخل المنطقة الشفافة",
          ["svt-humain-follicule-de-graaf"], "شفافية الأغلفة تتزايد لكشف القلب؛ نبضة LH تشق الجدار"),
        S("S05", "الإباضة والبييضة II", "process", "blender", 40,
          "تحرر بييضة II (100 µm) مع تاجها الإشعاعي وارتداد نواتها في الطور الثاني",
          ["svt-humain-appareil-feminin"], "كاميرا تتبع البييضة من الجريب إلى بداية البوق"),
        S("S06", "الدورة المزدوجة 28 يوماً", "data", "remotion", 80,
          "مخطط الدورة: منحنيات LH/FSH/الإستروجينات/البروجسترون فوق شريط بطانة الرحم ومحطات جريبية — ذروة LH عند اليوم 14",
          ["svt-humain-cycle-sexuel"], "LineChart تدريجي لكل هرمون بلونه؛ مزامنة المؤشر الزمني مع شريط البطانة"),
        S("S07", "تنظيم الدورة: رجوع موجب ثم سالب", "regulation", "hybrid", 65,
          "ذروة الإستروجينات تفجّر LH (رجوع موجب نادر) ثم البروجسترون يكبح المحور (رجوع سالب) — قلب الدرس",
          ["svt-humain-cycle-sexuel"], "سهمان متعاكسان اللون فوق المحور؛ بطاقة استثناء الارجاع الموجب"),
        S("S08", "تطبيق باك: قراءة منحنيات هرمونية", "application", "remotion", 35,
          "منحنيات امرأة: أين الإباضة؟ أين الحمل المحتمل؟ أين خلل الدورة؟",
          ["svt-humain-cycle-sexuel"], "مؤشر تفاعلي يتحرك ويوقف الزمن عند الأحداث"),
        S("S09", "خلاصة الفصل", "recap", "remotion", 25,
          "خريطة ذهادية: جهاز ← جريبات ← دورة مزدوجة ← تنظيم مزدوج الارجاع",
          [], "KineticText؛ شاشة ختام"),
    ],
    "quiz": [
        Q("لماذا تُعدّ بييضة II خلية غير مكتملة الانقسام الاختزالي؟",
          ["لأنها لم تدخل الانقسام أصلاً", "لأنها متوقفة في الطور الثاني وتكتمل فقط عند الإلقاح", "لأنها ثنائية الصيغة (2n)", "لأنها فقدت نواتها"],
          1, "البييضة تخرج متوقفة في الطور الثاني (ميتافاز II)؛ دخول النطفة يعيد تشغيل الانقسام فيتشكل الكرية القطبية الثانية."),
        Q("يُطلق على ارتفاع الإستروجينات قبل الإباضة تأثيره على إفراز LH اسم:",
          ["رجوع سالب", "رجوع موجب", "تثبيط تنافسي", "تحييد مناعي"],
          1, "ذروة الإستروجينات تحفز (لا تُكبح) ذروة LH — حالة نادرة من الرجوع الموجب تُفضي إلى الإباضة."),
        Q("ينزل الطمث عندما:",
          ["يصل البروجسترون ذروته", "يضمر الجسم الأصفر فيهبط البروجسترون", "ترتفع FSH", "تحدث الإباضة"],
          1, "ضمور الجسم الأصفر = سقوط البروجسترون = انسلاخ البطانة الإفرازية: هذا هو الطمث."),
    ],
    "assets": {
        "recommended": ["svt-humain-appareil-feminin", "svt-humain-ovaire-coupe",
                        "svt-humain-follicule-de-graaf", "svt-humain-cycle-sexuel",
                        "svt-humain-fecondation"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن الإباضة تحدث في كل مبيض بالتناوب الصارم شهرياً", "المبيضان يعملان معاً تحت نفس التنظيم الهرموني وقد تتبادل الأدوار دون انتظام صارم"),
        M("خلط البييضة I بالبييضة II", "الأولى داخل الجريب بلا انقسام مكتمل (2n) والثانية هي المحررة عند الإباضة (n متوقفة في الطور الثاني)"),
        M("الظن أن الطمث هو 'خسارة دم ملوث'", "بل انسلاخ بطانة رحمية هرموني المنشأ"),
    ],
    "references": [BOOK],
})

# ---- T1-C3 : la procréation
T1.append({
    "id": "t1-c3-procreation",
    "lessonId": "SVT4SE-PROCREATION",
    "slug": "procreation",
    "theme": {"id": "t1", "title": {"fr": THEMES["t1"][0], "ar": THEMES["t1"][1]}},
    "chapter": {"number": 3, "pages": {"start": 57, "end": 80}},
    "title": {"fr": "La procréation", "ar": "الولادة والإخصاب (التناسل)"},
    "durationTargetSec": 480,
    "objectives": [
        "Préciser les conditions et décrire les étapes de la fécondation et des premières étapes embryonnaires",
        "Connaître la composition et le mode d'action de la pilule contraceptive",
        "Reconnaître quelques causes de stérilité et des techniques de la procréation médicalement assistée (PMA)",
    ],
    "questions": [
        "ما شروط الإلقاح وأين يجري؟",
        "كيف تتطور البيضة الملقحة في الأيام الأولى؟",
        "كيف تمنع وسائل منع الحمل الإلقاح أو التعشيش؟",
        "متى نلجأ إلى الإخصاب طبي المساعد وبأي مراحل؟",
    ],
    "prerequisites":        [
        "الدورة الجنسية وتنظيمها الهرموني (الفصل الثاني)",
        "بنية البييضة II والنطفة",
    ],
    "keyTerms": [
        K("الإلقاح", "Fécondation", "اندماج مشيجين (n) لاسترجاع الصيغة (2n=46): تثبيت النطفة على المنطقة الشفافة ← دخول ← ردّ قشري يمنع تعدد الإلقاح"),
        K("المنطقة الشفافة", "Zone pellucide", "غلاف غليكوبروتيني يحيط بالبييضة؛ يصلبه الردّ القشري بعد دخول أول نطفة"),
        K("الانقسام الخلوي المبكر", "Segmentation", "انقسامات متساوية متتالية للبيضة الملقحة: 2 ← 4 ← توتية ← كيسة أريمية دون نمو حجمي"),
        K("الكيسة الأريمية", "Blastocyste", "الطور الخامس: غلاف أرومي مغذ + كتلة خلوية داخلية (الجنين المستقبلي) + جوف كيسي"),
        K("التعشيش", "Nidation", "انغراس الكيسة الأريمية في بطانة الرحم الإفرازية — يبدأ إفراز HCG فيمنع الطمث"),
        K("HCG", "HCG (gonadotrophine chorionique)", "هرمون تفرزه أغشية الجنين بعد التعشيش: يحافظ على الجسم الأصفر — وهو ما يكشفه اختبار الحمل"),
        K("مانع الحمل", "Contraceptif", "جزيء أو وسيلة تمنع الإلقاح أو التعشيش: حاجزية أو هرمونية أو داخل رحمية"),
        K("الإخصاب في الأنبوب ونقل الجنين", "FIVETE", "سحب بييضات بعد تحريض هرموني ← إلقاح مخبري ← زرع الجنين ← نقله إلى الرحم"),
    ],
    "concepts": [
        C("مراحل الإلقاح", "process", "أربع وضعيات متعاقبة لبييضة تحاط بالنطاف: اقتراب ← تلامس ← اندماج ← ردّ قشري متوهج", "blender", "reproduction",
          ["svt-humain-fecondation"]),
        C("الأطوار الجنينية الأولى", "process", "سلسلة تحوّل من بيضة بنواتين مشيجيتين إلى كيسة أريمية بجوف وكتلة داخلية", "blender", "reproduction",
          ["svt-humain-embryon-premiers-stades"]),
        C("وسائل منع الحمل", "reasoning", "بطاقات مقارنة: آلية كل وسيلة ومكان نقطة التأثير في مسار الإلقاح-التعشيش", "remotion", "sante",
          ["svt-humain-contraception"]),
        C("الإخصاب طبي المساعد", "process", "مسار من خمس محطات مرقمة لزوجين يعالجان العقم: من التحريض إلى النقل", "remotion", "sante",
          ["svt-humain-pma"]),
    ],
    "facts": [
        F("F01", "يجري الإلقاح في الثلث العلوي من البوق (الجزء الواسع) ويدوم نحو 24 ساعة", None, None, "medium"),
        F("F02", "الردّ القشري يمنع دخول أكثر من نطفة (أحادية الإلقاح) بتصلب المنطقة الشفافة", None, None),
        F("F03", "يصل الجنين طور الكيسة الأريمية بعد نحو 5 أيام من الإلقاح جاهزاً للتعشيش", "≈5", "أيام", "medium"),
        F("F04", "اختبار الحمل يكشف هرمون HCG المفرز بعد التعشيش مباشرة", None, None),
        F("F05", "الحبة المركّبة (إستروجين + بروجستيرون) تمنع الإباضة عبر كبح ذروة LH", None, None),
    ],
    "sections": [
        SEC("شروط الإلقاح ومراحله", "بييضة II حية + نطاف متحركة ذات قدرة إخصابية (بعد مسار في الطرق الأنثوية) في الثلث العلوي للبوق؛ تثبيت رأس النطفة ← ردّ قشري ← اندماج البرونواتين", ["مراحل الإلقاح"]),
        SEC("الأطوار الجنينية الأولى والتعشيش", "انقسامات مبكرة أثناء هبوط البوق ← توتية ← كيسة أريمية ← انغراس في البطانة الإفرازية (اليوم 6-7 تقريباً) ← إفراز HCG", ["الأطوار الجنينية الأولى"]),
        SEC("منع الحمل", "وسائل حاجزية (واقٍ) أو هرمونية (حبة مركّبة/صغرى: كبح الإباضة وتخييط المخاط) أو داخل رحمية (لولب: سمّية للنطاف) أو نهائية (تعقيم)", ["وسائل منع الحمل"]),
        SEC("العقم والإخصاب طبي المساعد", "أسباب العقم (انسداد البوقين، ضعف النطاف، اضطراب هرموني)؛ FIVETE: تحريض ← سحب ← إلقاح مخبري (أو ICSI) ← زرع ← نقل", ["الإخصاب طبي المساعد"]),
        SEC("قواعد صحية للحمل", "متابعة طبية، تغذية متوازنة، اجتناب التدخين والكحول والمخدرات والأدوية غير الموصوفة", []),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: سباق نحو بييضة واحدة", "intro", "remotion", 12,
          "حقل نجوم من النطاف يسبح نحو بييضة متوهجة وحيدة — 'من بين مئات الملايين واحدة فقط'",
          [], "جسيمات Parallax؛ تضييق تدريجي على البييضة"),
        S("S02", "مراحل الإلقاح", "process", "blender", 75,
          "بييضة II بتاجها الإشعاعي تستقبل النطاف: اقتراب ← تلامس المنطقة الشفافة ← دخول ← ردّ قشري متوهج يصدّ البقية",
          ["svt-humain-fecondation"], "تتابع الوضعيات الأربع بتحريك animate_fertilize؛ وميض الردّ القشري"),
        S("S03", "استرجاع الصيغة 2n=46", "mechanism", "remotion", 30,
          "نواتان مشيجيتان (n=23 لكل) تندمجان فتتكون البيضة 2n=46 — توازن كمي بصري",
          [], "CounterStat 23+23=46 مع دمج بصري للنواتين"),
        S("S04", "الأطوار الجنينية الأولى", "process", "blender", 65,
          "بيضة ← 2 ← 4 ← توتية ← كيسة أريمية بغلاف مغذ وكتلة داخلية وجوف، ثم انغراسها في بطانة إفرازية",
          ["svt-humain-embryon-premiers-stades"], "مورفينغ بين الأطوار الخمسة (--stage)؛ مقطع رحم يستقبل الكيسة"),
        S("S05", "اختبار الحمل: HCG", "data", "remotion", 30,
          "شريط اختبار: أجسام مضادة ملونة تلتقط HCG فيظهر الخط — الربط بين التعشيش والهرمون",
          [], "مخطط شريط تفاعلي؛ عدسة تكبير على موقع الالتقاط"),
        S("S06", "وسائل منع الحمل", "reasoning", "remotion", 70,
          "ست بطاقات: لكل وسيلة آليتها ونقطة تأثيرها (منع الإباضة/تخييط المخاط/صدّ النطاف/منع التعشيش)",
          ["svt-humain-contraception"], "بطاقات تنكشف تباعاً؛ شريط سفلي يقارن الحماية من الأمراض"),
        S("S07", "الإخصاب طبي المساعد FIVETE", "process", "remotion", 60,
          "خمس محطات مرقمة: تحريض ← سحب البييضات ← إلقاح مخبري ← زرع ← نقل — مع إشارة لحالات اللجوء",
          ["svt-humain-pma"], "مسار أرقام متحرك؛ لقطة مخبرية لحقن ICSI عند الذكر"),
        S("S08", "خلاصة المحور الأول كاملاً", "recap", "remotion", 30,
          "سلسلة كاملة: جهاز ذكري ← جهاز أنثوي ← إلقاح ← جنين ← تنظيم — خريطة المحور الأول",
          [], "KineticText متسلسل؛ دعوة للاشتراك"),
    ],
    "quiz": [
        Q("الردّ القشري بعد دخول النطفة يضمن:",
          ["تغذية البييضة", "أحادية الإلقاح بتصلب المنطقة الشفافة", "انقسام البييضة", "انغراس الجنين"],
          1, "تحرر الحبيبات القشرية يصلّب المنطقة الشفافة فتُصدّ النطاف الأخرى: إلقاح واحد فقط."),
        Q("يُكشف اختبار الحمل مبكراً الهرمون:",
          ["LH", "FSH", "HCG المفرز من أغشية الجنين", "البروجسترون"],
          2, "بعد التعشيش يفرز الجنين HCG الذي يحافظ على الجسم الأصفر — وهو ما يلتقطه الاختبار."),
        Q("تعمل الحبة المركّبة أساساً عبر:",
          ["قتل النطاف", "منع الإباضة بكبح ذروة LH", "منع الانغراس فقط", "إفراغ البوق"],
          1, "الإستروجين+البروجستيرون يبقيان مستوى رافعاً فيمنعان ذروة LH: لا إباضة."),
    ],
    "assets": {
        "recommended": ["svt-humain-fecondation", "svt-humain-embryon-premiers-stades",
                        "svt-humain-contraception", "svt-humain-pma",
                        "svt-humain-cycle-sexuel"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن اختبار الحمل يكشف الحمل قبل التعشيش", "الاختبار يلتقط HCG الذي لا يُفرز إلا بعد انغراس الكيسة الأريمية في البطانة"),
        M("خلط منع الحمل بالإجهاض", "الحبة المركّبة تمنع الإباضة أصلاً — لا علاقة لها بجنين معشش"),
        M("الظن أن الإلقاح يجري في الرحم", "بل في البوق"),
    ],
    "references": [BOOK],
})

# ================================================================ THÈME 2

T2 = []

# ---- T2-C1 : brassage de l'information génétique
T2.append({
    "id": "t2-c1-brassage-information-genetique",
    "lessonId": "SVT4SE-BRASSAGE",
    "slug": "brassage-genetique",
    "theme": {"id": "t2", "title": {"fr": THEMES["t2"][0], "ar": THEMES["t2"][1]}},
    "chapter": {"number": 1, "pages": {"start": 83, "end": 112}},
    "title": {"fr": "Le brassage de l'information génétique",
              "ar": "الخزم (إعادة الخلط) للمعلومة الوراثية"},
    "durationTargetSec": 450,
    "objectives": [
        "Préciser les rôles de la méiose et de la fécondation dans le brassage chromosomique",
        "Analyser et interpréter des résultats expérimentaux de dihybridisme",
        "Pratiquer une démarche hypothético-déductive avec les symboles et le vocabulaire du généticien",
        "Résoudre des problèmes de génétique",
    ],
    "questions": [
        "كيف تنتج الأمشاج توليفات وراثية جديدة لم توجد عند الأبوين؟",
        "ما الفرق بين الخزم البيني والخزم بين الصبغيات؟",
        "كيف تُفسّر نسب الطرز الظاهرية في تهجين سلالتين؟",
    ],
    "prerequisites": [
        "الانقسام الاختزالي ومراحله (من المرحلة الأولى)",
        "مفهوم الجين والحليل والطرز الظاهري والوراثي",
    ],
    "keyTerms": [
        K("الخزم بين الصبغيات", "Brassage interchromosomique", "توزيع مستقل للصبغيات المتماثلة في المرحلة الثانية: توليفات كروموسومية جديدة في الأمشاج"),
        K("الخزم داخل الصبغي", "Brassage intrachromosomique", "تبادل قطع بين كروماتيدات متماثلة (تصالب) في المرحلة الأولى: توليفات مورثية جديدة"),
        K("التصالب", "Crossing-over", "تبادل قطع الكروماتيدات بين صبغيين متماثلين في طور التزاوج بالانقسام الاختزالي"),
        K("التهجين الثنائي", "Dihybridisme", "متابعة حليلين معاً في تهجين: النسب النظرية 9:3:3:1 عند جينين مستقلين في F2"),
        K("السنتيمورغان", "Centimorgan (cM)", "وحدة المسافة على الخريطة العاملية: سنتيمورغان واحد = نسبة إعادة تركيب 1%"),
        K("بطاقة عاملية", "Carte factorielle", "تمثيل مواقع الجينات النسبية على الصبغي اعتماداً على نسب إعادة التركيب"),
        K("السلالة النقية", "Lignée pure", "أفراد متشابهو التزاوج يعطون جيلاً متجانساً: متماثلو اللواقح للمورثات المدروسة"),
    ],
    "concepts": [
        C("الخزم داخل الصبغي", "mechanism", "صبغيان متماثلان (كهرماني/سماوي) يتبادلان قطعاً فيتصالبان ثم ينفصلان معادَي التركيب", "blender", "genetics",
          ["svt-cellule-meiose"]),
        C("الخزم بين الصبغيات", "mechanism", "أزواج متماثلة تصطف بأوضاع مختلفة في المرحلة الثانية: 2ⁿ توليفة ممكنة", "blender", "genetics",
          ["svt-cellule-meiose"]),
        C("المقعد التزاوجي", "reasoning", "شبكة 4×4 تتقاطع فيها أمشاج F1 لتعطي الطرز الظاهرية بنسب 9:3:3:1 عند الاستقلال", "remotion", "genetics",
          ["svt-genetique-brassage"]),
        C("الترابط والخريطة العاملية", "reasoning", "نسب بعيدة عن 9:3:3:1 = جينان مرتبطان؛ المسافة بالسنتيمورغان تُرسم خريطة", "remotion", "genetics",
          ["svt-genetique-brassage"]),
    ],
    "facts": [
        F("F01", "سنتيمورغان واحد يقابل نسبة إعادة تركيب 1%", "1", "cM = 1%"),
        F("F02", "النظرية 9:3:3:1 في F2 تدل على استقلال جينين (تحقق مونديل الثاني) في ذبابة الخل", "9:3:3:1", None),
        F("F03", "عدد التوليفات الكروموسومية الممكنة في الأمشاج البشرية 2²³ بفضل الخزم بين الصبغيات", "2²³", None),
        F("F04", "يحدث التصالب في طور التزاوج من المرحلة الأولى للاختزالي (prophase I)", None, None),
    ],
    "sections": [
        SEC("سلوك الصبغيات خلال الاختزالي", "المرحلة الأولى: تصالب وتبادل قطع (خزم داخلي)؛ المرحلة الثانية: توزيع مستقل للمتماثلات (خزم بيني)", ["الخزم داخل الصبغي", "الخزم بين الصبغيات"]),
        SEC("التهجين الأحادي والثنائي", "من السلالات النقية إلى F1 المتجانسة ثم F2 المتفاوتة: رموز الجيني ومنهجية المقعد التزاوجي", ["المقعد التزاوجي"]),
        SEC("الاستقلال والترابط", "نسب F2 القريبة من 9:3:3:1 = استقلال؛ المتباعدة عنها = ترابط على صبغي واحد وإعادة تركيب بالتصالب", ["الترابط والخريطة العاملية"]),
        SEC("الخريطة العاملية", "ترتيب الجينات ومسافاتها على الصبغي اعتماداً على نسب إعادة التركيب (بوحدة السنتيمورغان)", ["الترابط والخريطة العاملية"]),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: لماذا لا يشبه الأخ أخاه تماماً؟", "intro", "remotion", 12,
          "صورتان لأخوين متشابهتين مختلفتان — سؤال التنوع يفتح الدرس",
          [], "SplitScreen؛ سؤال معلق"),
        S("S02", "الخزم داخل الصبغي: التصالب", "mechanism", "blender", 70,
          "صبغيان متماثلان يلتقيان، يتبادلان قطعة ملونة (أبوي كهرماني/أمي سماوي)، ثم ينفصلان بكروماتيدات معادة التركيب",
          ["svt-cellule-meiose"], "توهج منطقة التصالب؛ القطعة المعاد تدويرها بلون مميز أثناء الدوران"),
        S("S03", "الخزم بين الصبغيات", "mechanism", "blender", 50,
          "زوجان متماثلان يصطفان بوضعين مختلفين في المرحلة الأولى: أربع توليفات ممكنة من الأمشاج",
          ["svt-cellule-meiose"], "خطّان للاصطفاف يتبادلان؛ عدّاد توليفات 2ⁿ"),
        S("S04", "تهجين ذبابة الخل الثنائي", "reasoning", "remotion", 80,
          "سلالتان نقيتان ← F1 متجانسة ← F2: مقعد تزاوجي 4×4 بأمشاج ملونة وطرز 9:3:3:1",
          ["svt-genetique-brassage"], "شبكة تُبنى خلية خلية؛ أعمدة النسب تُرسم LineChart"),
        S("S05", "حين تخون النسب النظرية: الترابط", "reasoning", "remotion", 60,
          "نسب شاذة (كثرة الطرز الأبوية) = جينان مرتبطان؛ إعادة التركيب بالتصالب تُحسب نسبتها",
          ["svt-genetique-brassage"], "مقارنة عمودين: نظرية مقابل ملاحظة؛ حساب نسبة إعادة التركيب"),
        S("S06", "الخريطة العاملية", "application", "remotion", 45,
          "شريط صبغي تُوضع عليه الجينات بمسافات سنتيمورغانية محسوبة",
          [], "مسطرة متدرجة تُبنى؛ ثلاثة جينات تُرتّب بالمسافات"),
        S("S07", "خلاصة: الخزمان والإلقاح", "recap", "remotion", 30,
          "معادلة التنوع: خزم داخلي + خزم بيني + إلقاح عشوائي = فرد فريد",
          [], "KineticText للمعادلة؛ رقم 2²³ متحرك"),
    ],
    "quiz": [
        Q("في المرحلة الثانية للاختزالي يتحقق:",
          ["الخزم داخل الصبغي بالتصالب", "الخزم بين الصبغيات بالتوزيع المستقل", "استرجاع 2n", "تكوين السلاسل"],
          1, "التوزيع المستقل للمتماثلات في المرحلة الثانية هو الخزم بين الصبغيات؛ أما التصالب ففي المرحلة الأولى."),
        Q("نسبة إعادة تركيب 12% تعني مسافة عاملية:",
          ["1.2 cM", "12 cM", "24 cM", "88 cM"],
          1, "السنتيمورغان = 1% إعادة تركيب، فنسبة 12% تعني مسافة 12 سنتيمورغان بين الموقعين."),
        Q("في F2 لتهجين ثنائي بجينين مستقلين، النسبة الظاهرية المتوقعة:",
          ["3:1", "1:2:1", "9:3:3:1", "1:1:1:1"],
          2, "استقلال الجينين يعطي 9:3:3:1 — اختبار منديل الثاني."),
    ],
    "assets": {
        "recommended": ["svt-cellule-meiose", "svt-genetique-brassage", "svt-cellule-adn"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن التصالب يحدث بين كروماتيدتين أختين", "بل بين كروماتيدات صبغيين متماثلين"),
        M("خلف النسب الشاذة عن خلل الانقسام", "بل هي دليل الترابط"),
    ],
    "references": [BOOK],
})

# ---- T2-C2 : génétique humaine
T2.append({
    "id": "t2-c2-genetique-humaine",
    "lessonId": "SVT4SE-GENETIQUE-HUMAINE",
    "slug": "genetique-humaine",
    "theme": {"id": "t2", "title": {"fr": THEMES["t2"][0], "ar": THEMES["t2"][1]}},
    "chapter": {"number": 2, "pages": {"start": 113, "end": 140}},
    "title": {"fr": "La génétique humaine", "ar": "الوراثة البشرية"},
    "durationTargetSec": 450,
    "objectives": [
        "Reconnaître les particularités de la génétique humaine",
        "Expliquer le mode de transmission des caractères et des maladies héréditaires chez l'homme",
        "Être conscient des dangers de la consanguinité et de l'importance du diagnostic prénatal",
    ],
    "questions": [
        "لماذا يصعب دراسة الوراثة عند الإنسان؟",
        "كيف نقرأ شجرة عائلية ونستخرج نمط توارث صفة؟",
        "ما خطر زواج الأقارب؟ وما دور التشخيص قبل الولادة؟",
    ],
    "prerequisites": [
        "منهجية التحليل الوراثي والمقعد التزاوجي (الفصل الأول)",
        "الطرز الوراثية: متماثلة ومختلف اللواقح",
    ],
    "keyTerms": [
        K("الشجرة العائلية", "Arbre généalogique (pedigree)", "تمثيل أجيال عائلة: مربعات للذكور ودوائر للإناث؛ مصمت للمصاب ومنقّط للحامل السليم"),
        K("النمط النووي", "Caryotype", "الترتيب المعياري لصبغيات خلية في طور استوائي: 46 صبغياً (22 زوجاً جسمياً + زوج جنسي)"),
        K("الثلاثي 21", "Trisomie 21", "وجود ثلاثة صبغيات في الزوج 21 (47 صبغياً) بسبب انعدام انفصال: إعاقة ذهنية وملامح مميزة"),
        K("زواج الأقارب", "Consanguinité", "زواج أفراد يجمعهم سلف مشترك: يرفع احتمال اجتماع حليلين متنحيين مريضين عند الذرية"),
        K("التشخيص قبل الولادة", "Diagnostic prénatal", "البحث عن الشذوذات الصبغية والمورثية عند الجنين: بزل السلى (amniocentèse) وتحليل النمط النووي"),
        K("المورثة المرتبطة بـ X", "Hérédité liée à l'X", "صفات تحملها جينات الصبغي X: تظهر عند الذكور (XY) بنسبة أعلى إن كانت متنحية — كعمى الألوان"),
    ],
    "concepts": [
        C("خصوصية الوراثة البشرية", "reasoning", "لوح مقارنة: جيل طويل، أفراد قليلو النسل، لا تهجينات تجريبية — اعتماد الشجرة العائلية", "remotion", "genetics",
          ["svt-genetique-arbre-genealogique"]),
        C("قراءة الشجرة العائلية", "reasoning", "ثلاثة أجيال برموز دولية: مربع/دائرة، مصمت/منقّط، خط زواج وخط نسب — استنتاج النمط", "remotion", "genetics",
          ["svt-genetique-arbre-genealogique"]),
        C("النمط النووي والشذوذات", "structure", "23 زوجاً مرتبة تنازلياً بصفّين والزوج الجنسي XY/XX؛ الثلاثي 21 زوج ثلاثي", "blender", "genetics",
          ["svt-genetique-caryotype"]),
        C("زواج الأقارب والتشخيص", "reasoning", "حساب احتمالات اجتماع حليلين متنحيين؛ بزل السلى وقراءة نمط نووي جنيني", "hybrid", "genetics",
          ["svt-genetique-arbre-genealogique", "svt-genetique-caryotype"]),
    ],
    "facts": [
        F("F01", "النمط النووي البشري الطبيعي 46 صبغياً: 44 جسمياً + جنسيان (XX أو XY)", "46", "صبغياً"),
        F("F02", "الثلاثي 21 (متلازمة داون) = 47 صبغياً بثلاثة في الزوج 21", "47", "صبغياً"),
        F("F03", "عمى الألوان صفة متنحية مرتبطة بالصبغي X: يظهر عند الذكور أكثر لأنهم أحادي اللواقح فيها", None, None),
        F("F04", "قرية برج صالحي (نابل): حالة وبائية لِصَمَم خلقي متنحٍّ ساهم فيها زواج الأقارب (دراسة الكتاب)", None, None),
    ],
    "sections": [
        SEC("خصوصيات الوراثة البشرية", "لا تهجينات موجَّهة، جيل طويل، أولاد قليلون: الشجرة العائلية هي الأداة", ["خصوصية الوراثة البشرية"]),
        SEC("أنماط التوارث", "جسمي سائد/متنحٍ، مرتبط بـ X سائد/متنحٍ: قراءة الشجرة واستخراج الطرز الوراثية", ["قراءة الشجرة العائلية"]),
        SEC("الشذوذات الصبغية", "النمط النووي الطبيعي والثلاثي 21: انعدام انفصال في المرحلة الأولى أو الثانية", ["النمط النووي والشذوذات"]),
        SEC("زواج الأقارب والتشخيص قبل الولادة", "ارتفاع خطر الأمراض المتنحية عند السلف المشترك؛ بزل السلى وتحليل النمط النووي والاستشارة الوراثية", ["زواج الأقارب والتشخيص"]),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: علم الوراثة بلا مختبر تهجين", "intro", "remotion", 12,
          "برقية سؤال: كيف ندرس وراثة كائن لا نستطيع تهجينه؟ صورة شجرة عائلية قديمة",
          [], "TransitionStack؛ ظهور تدريجي للشجرة"),
        S("S02", "قواعد قراءة الشجرة", "reasoning", "remotion", 55,
          "مفتاح الرموز: مربع/دائرة، مصمت/منقّط، خطا الزواج والنسب — ثم شجرة ثلاثية الأجيال تُقرأ حيّة",
          ["svt-genetique-arbre-genealogique"], "إضاءة كل رمز عند تعريفه؛ تتبع الحليلات بألوان"),
        S("S03", "أنماط التوارث الأربعة", "reasoning", "remotion", 70,
          "أربع شجرات مصغرة: جسمي سائد (يظهر في كل جيل)، جسمي متنحٍ (يقفز جيلاً)، مرتبط بـ X سائد/متنحٍ",
          ["svt-genetique-arbre-genealogique"], "مقارنة أربعة ألواح؛ بطاقة استدلال لكل نمط"),
        S("S04", "النمط النووي", "structure", "blender", 55,
          "23 زوجاً بصفّين تتدرج أحجامها، سنتروميرات متوهجة، الزوج الجنسي XY — ثم نسخة الثلاثي 21",
          ["svt-genetique-caryotype"], "عدّ الأزواج عدّاً؛ تكبير الزوج 21 وإظهار الثلاثي"),
        S("S05", "عمى الألوان: وراثة مرتبطة بـ X", "application", "remotion", 50,
          "أم حاملة × أب سليم: بنات حاملات وأبناء نصفهم مصاب — مقعد تزاوجي بأمشاج X/Y",
          [], "شبكة أمشاج ملونة بالصبغيين؛ نسب ظاهرية متحركة"),
        S("S06", "زواج الأقارب: دراسة برج صالحي", "data", "remotion", 50,
          "خريطة تونس تتكثف في قرية معزولة؛ نسبة الصمم الخلقي ترتفع مع السلف المشترك — احتمالات ملموسة",
          [], "خريطة حرارية؛ CounterStat للاحتمالات قبل/بعد"),
        S("S07", "التشخيص قبل الولادة", "application", "hybrid", 45,
          "بزل السلى تحت إيكوغرافيا ← زرع الخلايا ← نمط نووي جنيني: قرار مستنير",
          ["svt-genetique-caryotype"], "تسلسل طبي واقعي؛ بطاقة الاستشارة الوراثية"),
        S("S08", "خلاصة ورسالة صحية", "recap", "remotion", 25,
          "خريطة: شجرة ← نمط ← احتمال ← تشخيص — مع رسالة الاستشارة قبل الزواج",
          [], "KineticText؛ شاشة ختام"),
    ],
    "quiz": [
        Q("صفة متنحية مرتبطة بالصبغي X تظهر عند:",
          ["الذكور والإناث بالتساوي", "الذكور أكثر لأنهم يحملون X واحداً", "الإناث فقط", "الجيل الأول فقط"],
          1, "الذكر XY يحمل X واحداً: حليل متنحٍ واحد يكفي لظهور الصفة — لذا عمى الألوان أكثر عند الذكور."),
        Q("في النمط النووي لثلاثي 21 يكون العدد الكلي:",
          ["46 صبغياً", "45 صبغياً", "47 صبغياً", "44 صبغياً"],
          2, "زوج 21 يضم ثلاثة صبغيات بدل اثنين: 44 جسمياً + 3 + جنسيان = 47."),
        Q("خطر زواج الأقارب يكمن في:",
          ["رفعه احتمال اجتماع حليلين متنحيين متماثلين من سلف مشترك", "إحداث طفرات جديدة", "رفع عدد الصبغيات", "منع الإلقاح"],
          0, "السلف المشترك يرفع احتمال وراثة الحليل المريض من الجهتين معاً: زيادة نسبة المصابين بالأمراض المتنحية."),
    ],
    "assets": {
        "recommended": ["svt-genetique-arbre-genealogique", "svt-genetique-caryotype",
                        "svt-cellule-meiose"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن كل صفة غائبة في جيل تختفي نهائياً", "الحليل المتنحي ينتقل صامتاً"),
        M("خلط الشذوذ العددي بالمرض المورثي", "الثلاثي 21 زيادة صبغ كامل (47) بينما المرض المورثي خلل حليل واحد — عرضهما على النمط النووي يفصل بينهما"),
    ],
    "references": [BOOK],
})

# ================================================================ THÈME 3

T3 = [{
    "id": "t3-evolution-biologique",
    "lessonId": "SVT4SE-EVOLUTION",
    "slug": "evolution-biologique",
    "theme": {"id": "t3", "title": {"fr": THEMES["t3"][0], "ar": THEMES["t3"][1]}},
    "chapter": {"number": 0, "pages": {"start": 141, "end": 160}},
    "title": {"fr": "L'évolution biologique — phylogénie et spéciation",
              "ar": "التطور الحيوي — التطور النوعي والتنوع النوعي"},
    "durationTargetSec": 420,
    "objectives": [
        "Argumenter l'idée de l'évolution par les données de l'anatomie comparée, de l'embryologie et de la biologie moléculaire",
        "Établir des phylogénies",
        "Expliquer les mécanismes de l'évolution et de la spéciation",
    ],
    "questions": [
        "ما الذي يثبت أن الأنواع الحالية تنحدر من سلف مشترك؟",
        "كيف نبني شجرة تطورية من صفات متماثلة؟",
        "كيف ينتج الانتقاء الطبيعي نوعاً جديداً؟",
    ],
    "prerequisites": [
        "الانتقاء الطبيعي (من السنة السابقة)",
        "مفهوم الصفة المتماثلة (homologie)",
    ],
    "keyTerms": [
        K("الشجرة التطورية", "Arbre phylogénétique", "تمثيل متفرع للقرابة بين أنواع (حالية وأحفورية) انطلاقاً من سلف مشترك"),
        K("التماثل", "Homologie", "بنية نفس الأصل والتخطيط بوظائد مختلفة: ساعد أمامي لإنسان/جَناح طائر/زعنفة — دليل سلف مشترك"),
        K("السلف المشترك", "Ancêtre commun", "النقطة الجذرية للشجرة: نوع انحدرت منه مجموعات بالتفرع المتعاقب"),
        K("التنوع النوعي", "Spéciation", "نشوء نوع جديد بالعزل (جغرافي غالباً) وت积累 فرقات وراثية حتى التعذر التزاوجي"),
        K("الانتقاء الطبيعي", "Sélection naturelle", "تفضيل البيئة للأفراد الأكثر ملاءمة: تكرار تكاثري يغيّر ترددات الحليلات في الجمهرة"),
        K("التنوع الوراثي", "Polymorphisme", "تعدد الحليلات في جمهرة: المادة الخام التي يعمل عليها الانتقاء"),
    ],
    "concepts": [
        C("حجج التطور", "reasoning", "ثلاث لوحات متجاورة: تشريح مقارن (ساعد أمامي)، أجنة متقاربة، جزيئات (سلاسل بروتينية متشابهة)", "remotion", "evolution",
          ["svt-evolution-phylogenie"]),
        C("بناء الشجرة التطورية", "reasoning", "سلف مشترك في اليمين يتفرع: كل عقدة صفة مبتكرة، الأطراف أنواع حالية", "remotion", "evolution",
          ["svt-evolution-phylogenie"]),
        C("آلية التنوع النوعي", "process", "جمهرة تُقسّمها حاجز جغرافي؛ فرقتان تتراكلان فرقات حتى تعجزا عن التزاوج: نوعان", "hybrid", "evolution",
          ["svt-evolution-phylogenie"]),
    ],
    "facts": [
        F("F01", "الساعد الأمامي للفقاريات الأرضية بنية متماثلة: عظم واحد ثم عظمان ثم مجموعة — أصل مشترك رغم اختلاف الوظيفة", None, None),
        F("F02", "تشابه المراحل الجنينية المبكرة للفقاريات (شرائط وخياشيم) دليل قرابة تطورية", None, None),
        F("F03", "مقارنة تسلسل الجزيئات (كالسيتوكروم) تعكس القرابة: كلما تشابه التسلسل قرب النوعان", None, None),
        F("F04", "العزل الجغرافي أشيع بدايات التنوع النوعي: جمهرتان منفصلتان تتجاوزان عتبة التعذر التزاوجي", None, None),
    ],
    "sections": [
        SEC("حجج التطور", "التشريح المقارن، علم الأجنة، الجزيئات الحيوية: كلها تشير إلى سلف مشترك وتفرعات متعاقبة", ["حجج التطور"]),
        SEC("قراءة وبناء الشجرة", "الصفات المبتكرة عقد، والأنواع أطراف؛ بناء شجرة من جدول صفات", ["بناء الشجرة التطورية"]),
        SEC("آليات التطور والتنوع", "التنوع الوراثي (طفرات وخزم) + الانتقاء الطبيعي + العزل = تنوّع نوعي متعاقب", ["آلية التنوع النوعي"]),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: هل كانت الحياة دائماً هكذا؟", "intro", "remotion", 12,
          "مشهد طبيعي تتقادم ألوانه إلى أحفوريات — الزمن العميق يفتح المحور الثالث",
          [], "تدرج زمني؛ عنوان ينبثق"),
        S("S02", "التماثل: بنية واحدة وظائف عديدة", "reasoning", "remotion", 60,
          "أربعة أطراف أمامية (إنسان/خفاش/طائر/دلفين) تتكشف عن نفس العظام بألوان متطابقة",
          [], "RevealIt متزامن للعظام الملونة؛ بطاقة homologie"),
        S("S03", "حجة الجنين والجزيء", "data", "remotion", 45,
          "أجنة فقاريات متتابعة متشابهة؛ ثم شريطا حمض أميني يتطابقان إلا نقاط قليلة",
          [], "شريطا تسلسل ينزلقان؛ نقاط الاختلاف تومض"),
        S("S04", "بناء الشجرة التطورية", "reasoning", "remotion", 75,
          "سلف مشترك يتفرع: عمود فقري ← أطراف ← بيض بسلّة ← ريش، وأسماك وبرمائيات وزواحف وطيور وثدييات أطرافاً",
          ["svt-evolution-phylogenie"], "تفرّع حي عقدة عقدة؛ كل صفة مبتكرة تُعلَّق على عقدتها"),
        S("S05", "الانتقاء الطبيعي", "process", "remotion", 55,
          "جمهرة فراشات متعددة الألوان: تغيّر بيئي يفضل لوناً فتتغير النسب عبر الأجيال",
          [], "BarChart لألوان الجمهرة جيلاً بعد جيل"),
        S("S06", "التنوع النوعي بالعزل", "process", "hybrid", 60,
          "حاجز جبل يشق جمهرة؛ فرقتان تتراكلان فرقات (طفرات وانتقاء) حتى يتعذر التزاوج عند زوال الحاجز",
          ["svt-evolution-phylogenie"], "خريطة تنشق؛ عدّاد اختلافات وراثية؛ تجربة تزاوج تفشل"),
        S("S07", "خلاصة: شجرة الحياة المستمرة", "recap", "remotion", 25,
          "الشجرة كاملة تتلألأ: التنوع نتيجة مستمرة لا حدثاً منتهياً",
          [], "KineticText؛ دعوة للمحور الرابع"),
    ],
    "quiz": [
        Q("بنية الساعد الأمامي عند الإنسان والطائر تمثل:",
          ["تشابها (analogie) وظيفياً", "تماثلاً (homologie) أصلياً", "طفرة عكسية", "تطوراً متقارباً"],
          1, "نفس العظام بنفس التخطيط رغم اختلاف الوظيفة: تماثل أصلي يثبت سلفاً مشتركاً."),
        Q("تُمثَّل الصفة المبتكرة في الشجرة التطورية:",
          ["على طرف الفرع", "على العقدة (نقطة التفرع)", "على الجذر دائماً", "خارج الشجرة"],
          1, "كل عقدة حدث تطوري: صفة جديدة مشتركة لكل ما بعدها من أنسال."),
        Q("يبدأ التنوع النوعي عادة بـ:",
          ["انقراض مفاجئ", "عزل جغرافي بين شطرَي جمهرة", "زيادة عدد الصبغيات عند الفرد", "تهجين تجريبي"],
          1, "العزل الجغرافي يفصل جينات الشطرين فيتراكلان فرقات مستقلة حتى التعذر التزاوجي."),
    ],
    "assets": {
        "recommended": ["svt-evolution-phylogenie", "svt-cellule-meiose"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن التطور سلم نحو الكمال", "بل شجرة متفرعة بلا اتجاه مسبق"),
        M("الظن أن الفرد يتطور", "بل الجمهرة عبر الأجيال"),
    ],
    "references": [BOOK],
}]

# ================================================================ THÈME 4

T4 = []

# ---- T4-C1 : le tissu nerveux
T4.append({
    "id": "t4-c1-tissu-nerveux",
    "lessonId": "SVT4SE-TISSU-NERVEUX",
    "slug": "tissu-nerveux",
    "theme": {"id": "t4", "title": {"fr": THEMES["t4"][0], "ar": THEMES["t4"][1]}},
    "chapter": {"number": 1, "pages": {"start": 162, "end": 173}},
    "title": {"fr": "Le tissu nerveux", "ar": "النسيج العصبي"},
    "durationTargetSec": 390,
    "objectives": [
        "Indiquer les éléments constitutifs du tissu nerveux",
        "Décrire la structure de la cellule nerveuse",
        "Préciser l'organisation du tissu nerveux",
    ],
    "questions": [
        "من ماذا يتكون النسيج العصبي؟",
        "كيف تبدو الخلية العصبية وما أقسامها؟",
        "كيف ينتج كمون العمل وكيف ينتقل؟",
    ],
    "prerequisites": [
        "الخلية وغشاؤها الهيولي",
        "بنية الجهاز العصبي المركزي والمحيطي (من السنوات السابقة)",
    ],
    "keyTerms": [
        K("العصبون", "Neurone", "الخلية العصبية: جسم خلوي بتغصنات يستقبل + محوار ينقل الرسالة + نهايات مشبكية"),
        K("المشبك", "Synapse", "منطقة اتصال بين عصبون وآخر أو خلية قابلة للاستثارة: نهاية قبلية، شق، غشاء بعدي بمستقبلات"),
        K("كمون الراحة", "Potentiel de repos", "الفرق الكهربائي عبر غشاء العصبون غير المثار: نحو −70 mV بفضل تدرّج أيوني تحافظ عليه مضخة Na⁺/K⁺"),
        K("كمون العمل", "Potentiel d'action", "انعكاس مؤقت لاستقطاب الغشاء عند بلوغ العتبة: صعود بدخول Na⁺ (نحو +30 mV) ثم هبوط بخروج K⁺"),
        K("العتبة", "Seuil d'excitabilité", "القيمة (نحو −50 mV) التي إذا بلغها كمون محلي انطلق كمون عمل كامل — قانون الكل أو لا شيء"),
        K("غمد الميالين", "Myéline", "غلاف عازل بأحياز بينية عند العصبونات المُميلينة: يسرّع الانتقال بالمجان قافزاً"),
        K("الناقل العصبي", "Neurotransmetteur", "جزيء يُحرَّر بالإفراز الخلوي في الشق المشبكي ويثبت على مستقبلاته فيغيّر نشاط الخلية البعدية"),
        K("الدبق العصبي", "Névroglie", "خلايا داعمة للنسيج العصبي: تغذية وعزل ومحافظة على الوسط (خلايا شوان تفرز الميالين)"),
    ],
    "concepts": [
        C("بنية العصبون", "structure", "عصبون ثلاثي الأبعاد: جسم بتغصنات شجرية، محوار مُميليني بأحياز، نهايات متفرعة", "blender", "neuro",
          ["svt-nerveux-neurone"]),
        C("المشبك الكيميائي", "mechanism", "أربع حالات متعاقبة: حويصلات بعيدة ← اقتراب ← إفراغ في الشق ← تثبيت على مستقبلات متوهجة", "blender", "neuro",
          ["svt-nerveux-synapse"]),
        C("كمون العمل", "data", "منحنى mV/ms بأربع مناطق ملونة: نزع استقطاب، إعادة، فرط استقطاب، عودة — بقيم الكتاب", "remotion", "neuro",
          ["svt-nerveux-potentiel-action"]),
        C("قانون الكل أو لا شيء والتردد", "reasoning", "دون العتبة لا رسالة؛ فوقها كمون كامل — الشدة تُرمَّز بتردد الكمونات لا بسعتها", "remotion", "neuro",
          ["svt-nerveux-potentiel-action"]),
    ],
    "facts": [
        F("F01", "كمون الراحة عند العصبون نحو −70 mV", "−70", "mV"),
        F("F02", "عتبة الانطلاق نحو −50 mV: دونها لا كمون عمل، وببلوغها كمون كامل", "−50", "mV"),
        F("F03", "ذروة كمون العمل نحو +30 mV", "+30", "mV"),
        F("F04", "تمنع الفترة اللاجمة (quelques ms) انطلاق كمون جديد فوراً — أصل الترميز الترددي", None, None),
        F("F05", "ينقل المحوار المُميليني الرسالة قفزاً من حيّز لحيّز — أسرع بكثير من الانتشار المتصل", None, None),
    ],
    "sections": [
        SEC("عناصر النسيج العصبي", "العصبونات (استقبال وإنتاج ونقل) والخلايا الدبقية (دعم وعزل وتغذية) — النسيج المركزي والمحيطي", ["بنية العصبون"]),
        SEC("بنية العصبون", "جسم خلوي + تغصنات + محوار بغمد مياليني ونهايات؛ نقاط الاصطناع العصبي-العصبي", ["بنية العصبون"]),
        SEC("كمون الراحة وكمون العمل", "تدرّج أيوني محفوظ بمضخة Na⁺/K⁺؛ عند العتبة: دخول Na⁺ (صعود) ثم خروج K⁺ (هبوط) — قانون الكل أو لا شيء", ["كمون العمل"]),
        SEC("الانتقال المشبكي", "وصول الكمون ← دخول Ca²⁺ ← إفراغ الحويصلات ← تثبيت الناقل على المستقبلات ← كمون بعدي", ["المشبك الكيميائي"]),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: شبكة 86 مليار خلية", "intro", "remotion", 12,
          "شبكة عصبية تتوهج نبضاتها كمدن ليلية — مقدمة النسيج العصبي",
          [], "جسيمات وامضة؛ CounterStat 86 مليار"),
        S("S02", "بنية العصبون", "structure", "blender", 60,
          "عصبون عملاق: تغصنات تستقبل، جسم خلوي، محوار بغمد مياليني بأحياز، نهايات مشبكية",
          ["svt-nerveux-neurone"], "دوران بطيء؛ توهج كل قسم عند تسميته"),
        S("S03", "كمون الراحة: بطارية الغشاء", "mechanism", "remotion", 40,
          "غشاء بمضخة Na⁺/K⁺ يبقي الداخل سالباً (−70 mV): تدرّج أيوني مرسوم",
          [], "مخطط أيونات بمضخة دوارة؛ فولتميتر يشير إلى −70"),
        S("S04", "كمون العمل: انفجار كهربائي", "data", "remotion", 75,
          "منحنى كمون العمل بأربع مراحل ملونة: نزع استقطاب بدخول Na⁺ ← إعادة بخروج K⁺ ← فرط ← عودة",
          ["svt-nerveux-potentiel-action"], "LineChart تدريجي مع قنوات تفتح وتغلق بمزامنة المنحنى"),
        S("S05", "قانون الكل أو لا شيء", "reasoning", "remotion", 40,
          "منبه دون العتبة: لا شيء؛ عند العتبة: كمون كامل؛ أقوى: نفس السعة بتردد أعلى",
          ["svt-nerveux-potentiel-action"], "ثلاث محفزات وشاشة رصد؛ الترميز الترددي"),
        S("S06", "المشبك: من كهرباء إلى كيمياء", "mechanism", "blender", 70,
          "نهاية قبلية: حويصلات تنجذب ← تفرغ في الشق ← جزيئات ناقلة تعبر ← مستقبلات تتوهج",
          ["svt-nerveux-synapse"], "تبديل --stage في أربع لقطات؛ جزيئات NT كهرمانية"),
        S("S07", "خلاصة الفصل", "recap", "remotion", 25,
          "سلسلة: استقبال (تغصنات) ← إنتاج (جسم) ← نقل (محوار) ← مرور (مشبك)",
          [], "KineticText؛ شاشة ختام"),
    ],
    "quiz": [
        Q("يعود كمون الراحة أساساً إلى:",
          ["خروج الكلور فجأة", "تدرّج أيوني يحفظه مضخة Na⁺/K⁺", "دخول الصوديوم", "غياب الأيونات"],
          1, "المضخة تُبقي Na⁺ خارجياً وK⁺ داخلياً: داخل سالب نحو −70 mV."),
        Q("مرحلة نزع الاستقطاب في كمون العمل سببها:",
          ["خروج K⁺", "دخول واسع وسريع لـ Na⁺", "دخول Cl⁻", "توقف المضخة"],
          1, "قنوات Na⁺ جهديّة تفتح فيدخل الصوديوم: داخل يصبح موجباً نحو +30 mV."),
        Q("إذا وصل منبّه دون العتبة فإن العصبون:",
          ["ينتج كموناً صغيراً متناسباً", "لا ينتج كمون عمل", "ينتج كمونين", "يفقد كمون الراحة"],
          1, "قانون الكل أو لا شيء: دون −50 mV لا انطلاق؛ الشدة تُرمَّز بالتردد لا بالسعة."),
    ],
    "assets": {
        "recommended": ["svt-nerveux-neurone", "svt-nerveux-synapse",
                        "svt-nerveux-potentiel-action"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن الإشارة العصبية 'تيار كهربائي سلكي'", "بل كمونات غشائية ومواد كيميائية"),
        M("الظن أن الشدة تُرمَّز بسعة الكمون", "بل بتردده"),
    ],
    "references": [BOOK],
})

# ---- T4-C2 : le réflexe myotatique
T4.append({
    "id": "t4-c2-reflexe-myotatique",
    "lessonId": "SVT4SE-REFLEXE-MYOTATIQUE",
    "slug": "reflexe-myotatique",
    "theme": {"id": "t4", "title": {"fr": THEMES["t4"][0], "ar": THEMES["t4"][1]}},
    "chapter": {"number": 2, "pages": {"start": 174, "end": 207}},
    "title": {"fr": "Étude d'une réaction motrice : le réflexe myotatique",
              "ar": "دراسة فعل حركي: المنعكس العضلي (المَيطاني)"},
    "durationTargetSec": 420,
    "objectives": [
        "Identifier les supports anatomiques du réflexe myotatique",
        "Expliquer la naissance, la propagation et la transmission du message nerveux",
        "Expliquer le rôle intégrateur des centres nerveux",
    ],
    "questions": [
        "لماذا يضرب الطبيب الوتر بالمرقمة؟",
        "ما المسار الكامل للمنعكس العضلي؟",
        "ما دور النخاع الشوكي كمركز تكامل؟",
    ],
    "prerequisites": [
        "بنية العصبون والمشبك وكمون العمل (الفصل الأول)",
    ],
    "keyTerms": [
        K("المنعكس العضلي", "Réflexe myotatique", "تقلص عضلي لا إرادي ناتج عن مدّها: منعكس أحادي المشبك (rotulien، أخيلي) مركزه النخاع الشوكي"),
        K("المغزل العصبي العضلي", "Fuseau neuromusculaire", "مستقبل حسي داخل العضلة يتحسس امتدادها ويحول الطاقة الميكانيكية إلى كمون مستقبل"),
        K("قوس المنعكس", "Arc réflexe", "الحلقة الكاملة: مستقبل ← عصبون حسي ← مركز (نخاع) ← عصبون محرك ← ناقل عصبي-عضلي ← عضلة"),
        K("النخاع الشوكي", "Moelle épinière", "حبل عصبي في القناة الفقرية: مادة رمادية على شكل فراشة (قرون ظهرية وبطنية) في مادة بيضاء"),
        K("التكامل العصبي", "Intégration nerveuse", "قدرة مركز عصبي على جمع رسائل مثبطة ومنبهة وإنتاج رد ملائم: سماحية، تثبيط، توجيه"),
        K("الكمون المستقبلي", "Potentiel de récepteur", "كمون متدرج يتناسب مع شدة المنبه في نهاية عصبون حسي (موقع التحول)"),
        K("العصبون البيني", "Interneurone", "عصبون صغير داخل النخاع يربط عصبوناً بآخر: أساس الحلقات متعددة المشابك والتثبيط المتبادل"),
    ],
    "concepts": [
        C("قوس المنعكس العضلي", "structure", "مقطع نخاعي كامل الحلقة: مغزل حسي ← عقدة ظهرية ← مشبك ← قرن بطني ← عضلة", "blender", "neuro",
          ["svt-nerveux-arc-reflexe"]),
        C("التحول في المستقبل", "mechanism", "مطرقة تمدّ العضلة ← المغزل يولّد كموناً مستقبلياً متناسباً مع الشدة", "hybrid", "neuro",
          ["svt-nerveux-arc-reflexe"]),
        C("التكامل النخاعي", "mechanism", "المشبك المركزي: رسائل منبهة ومثبطة تجتمع على العصبون المحرك فيتخذ قرار التقلص", "blender", "neuro",
          ["svt-nerveux-synapse"]),
    ],
    "facts": [
        F("F01", "المنعكس الدوراني (rotulien) أحادي المشبك: عصبون حسي Ia يشتبك مباشرة على العصبون المحرك", None, None),
        F("F02", "إصابة النخاع الشوكي السفلى تُزيل المنعكس الدوراني، وقطع العصب الوركي يبطله — تحديد المسار", None, None),
        F("F03", "الإثارة المتزامنة للطرق الصاعدة يوقف تقلص العضلة المضادة: تثبيط متبادل بالعصبونات البينية", None, None),
    ],
    "sections": [
        SEC("مظاهر المنعكس العضلي", "ضربة على الوتر ← مدّ العضلة ← تقلص لا إرادي فوري: اختبار سريري (دوراني/أخيلي)", ["قوس المنعكس العضلي"]),
        SEC("مستقبلات وأعصاب المسار", "المغزل العصبي العضلي مستقبلاً؛ العصبون الحسي Ia بعقدته الظهرية؛ العصبون المحرك بقرنه البطني", ["قوس المنعكس العضلي", "التحول في المستقبل"]),
        SEC("المركز: النخاع الشوكي", "قرن ظهري يستقبل وقرن بطني يصدر؛ عصبونات بينية للمنعكسات المركبة والتثبيط المتبادل", ["التكامل النخاعي"]),
        SEC("سرعة الرسالة وتشريحها", "قياس سرعة التوصيل بأسجلة قطب مستحث: التحقق من سلامة المسار (سريرياً)", []),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: المطرقة والركبة", "intro", "remotion", 12,
          "مقطع فحص طبي: ضربة مطرقة ورَفعة ساق لاإرادية — سؤال: ماذا حدث في جسمك؟",
          [], "لقطة واقعية مرسومة؛ تقريب على الركبة"),
        S("S02", "تشريح الحلقة", "structure", "blender", 70,
          "القوس كاملاً: مغزل في العضلة ← عصبون حسي بعقدة ظهرية ← فراشة نخاعية بمشبك متوهج ← عصبون محرك ← ليف عضلي",
          ["svt-nerveux-arc-reflexe"], "تتبع بالألوان: سماوي حسي، كهرماني محرك، مرجاني المشبك؛ دوران حول النخاع"),
        S("S03", "تحول الطاقة في المغزل", "mechanism", "hybrid", 45,
          "مدّ العضلة يمطط المغزل فتتولد كمونات مستقبلية متناسبة ثم كمونات عمل بتردد يتناسب مع الشدة",
          ["svt-nerveux-arc-reflexe", "svt-nerveux-potentiel-action"], "مخطط مغزل يتمطط؛ راسم كمونات حي"),
        S("S04", "داخل النخاع: المشبق المركزي", "mechanism", "blender", 55,
          "نهاية العصبون الحسي تفرغ ناقلها على زوائد العصبون المحرك في القرن البطني — قرار التقلص",
          ["svt-nerveux-synapse"], "استعمال مشهد المشبك بوضعية الإفراغ؛ توهج المستقبلات"),
        S("S05", "التكامل: منعكسات وتثبيط متبادل", "mechanism", "hybrid", 55,
          "عصبونات بينية: منعكس مركب، تثبيط العضلة المضادة، وصول رسائل عليا يعدّل الاستجابة",
          ["svt-nerveux-synapse", "svt-nerveux-arc-reflexe"], "مخطط بتجميع بصري لمداخل متعددة على المحرك"),
        S("S06", "تطبيق باك: تحليل أسجلة", "application", "remotion", 45,
          "أسجلة قطبين: كمونات عضلية ومسافة زمنية ← حساب سرعة التوصيل واستنتاج سلامة أو إصابة",
          [], "راسم أسجلة حقيقي من الكتاب؛ خطوات حساب مبررة"),
        S("S07", "خلاصة الفصل", "recap", "remotion", 25,
          "خريطة القوس بخمسة مفاصل ملوّنة مع زمن المنعكس (~50 ms)",
          [], "KineticText؛ زمن إجمالي متحرك"),
    ],
    "quiz": [
        Q("المنعكس الدوراني منعكس:",
          ["لا إرادي أحادي المشبك مركزه النخاع الشوكي", "إرادي مركزه المخيخ", "لا إرادي متعدد المشابك مركزه البصلة", "هرموني"],
          0, "مدّ العضلة ← عصبون Ia يشتبك مباشرة على المحرك في النخاع: أحادي المشبك ولاإرادي."),
        Q("يقع جسم العصبون الحسي في المنعكس العضلي في:",
          ["القرن الظهري للنخاع", "العقدة الجذرية الظهرية خارج النخاع", "المغزل العصبي العضلي", "القرن البطني"],
          1, "العصبونات الحسية أولية: أجسامها في العقد (ganglions) الجذرية الظهرية خارج النخاع."),
        Q("التثبيط المتبادل يظهر عند:",
          ["انقباض العضلة وتقلص مضادتها معاً", "انقباض عضلة مع تثبيط مضاتها عبر عصبون بيني مثبط", "غياب المنعكس", "إرهاق العصبون"],
          1, "عصبون بيني مثبط يكبح العصبون المحرك للعضلة المضادة: حركة سلسة متناسقة."),
    ],
    "assets": {
        "recommended": ["svt-nerveux-arc-reflexe", "svt-nerveux-synapse",
                        "svt-nerveux-neurone", "svt-nerveux-potentiel-action"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن المنعكس 'يصعد إلى الدماغ ثم ينزل'", "المسار نخاعي مباشر لا إرادي"),
        M("خلط العقدة الجذرية الظهرية بالقرن الظهري", "الأولى كتلة أجسام عصبونات حسية خارج النخام، والثاني جزء الفراشة الرمادية داخل النخام"),
    ],
    "references": [BOOK],
})

# ---- T4-C3 : le muscle squelettique
T4.append({
    "id": "t4-c3-muscle-squelettique",
    "lessonId": "SVT4SE-MUSCLE",
    "slug": "muscle-squelettique",
    "theme": {"id": "t4", "title": {"fr": THEMES["t4"][0], "ar": THEMES["t4"][1]}},
    "chapter": {"number": 3, "pages": {"start": 208, "end": 226}},
    "title": {"fr": "Le fonctionnement du muscle squelettique",
              "ar": "عمل العضلة الهيكلية"},
    "durationTargetSec": 420,
    "objectives": [
        "Décrire la structure et l'ultrastructure du muscle squelettique",
        "Expliquer la transmission du message nerveux de la fibre nerveuse à la fibre musculaire",
        "Expliquer le mécanisme de la contraction musculaire (énergie chimique → énergie mécanique)",
    ],
    "questions": [
        "كيف تنتقل الرسالة من العصبون إلى الليف العضلي؟",
        "ما الذي ينزلق فوق ماذا داخل القسيم العضلي؟",
        "من أين تأتي طاقة التقلص وكيف تُحوَّل؟",
    ],
    "prerequisites": [
        "المشبك الكيميائي (الفصل الأول) والمنعكس العضلي (الفصل الثاني)",
        "الخلية ومتقدراتها والـATP",
    ],
    "keyTerms": [
        K("المفصل العصبي العضلي", "Jonction neuromusculaire", "مشبك متخصص: نهاية محركة متفرعة فوق الليف العضلي، أستيل كولين، وأثنات تحت عصبية غنية بالمستقبلات"),
        K("الليف العضلي", "Fibre musculaire", "خلية عضلية عملاقة متعددة الأنوية بجهاز T وسرقة شبكية ومتقدرات وألياف قسيمية"),
        K("القسيم العضلي", "Sarcomère", "الوحدة التعاقبية بين خطّي Z: خيوط أكتين رقيقة وخيوط ميوسين سميكة برؤوس مُحلِّلة للـATP"),
        K("نظرية الانزلاق", "Théorie du glissement", "التقلص = انزلاق الأكتين فوق الميوسين (تقارب خطّي Z) دون تقصّر الخيوط نفسها"),
        K("الاقتران إثارة-تقلص", "Couplage excitation-contraction", "كمون عمل الليف ← أنابيب T ← إطلاق Ca²⁺ من السرقة الشبكية ← ارتباط التروبونين ← انزلاق"),
        K("ATP", "ATP (adénosine triphosphate)", "عملة الطاقة الخلوية: تحللها (نحو 30 kJ/مول) لدى رؤوس الميوسين يموّن انزلاق الخيوط"),
        K("التترانية والرعشة", "Tétanos / secousse", "تقلص واحد = رعشة؛ ترددات عالية تتراكم التقلصات = تترانية (كزاز) قصوى"),
    ],
    "concepts": [
        C("البنية المتداخلة للعضلة", "structure", "تداخل هرمي: عضلة ← حزم ← ألياف ← ليفي عضلي ← قسيم عضلي بخطوط Z", "hybrid", "muscle",
          ["svt-nerveux-sarcomere"]),
        C("المفصل العصبي العضلي", "mechanism", "نهاية محركة ببصلات فوق ليف عضلي بأثنات: ACh يُفرغ ويثبت على مستقبلاته فينبعث كمون الليف", "blender", "neuro",
          ["svt-nerveux-jonction-neuromusculaire"]),
        C("انزلاق الخيوط", "mechanism", "وضعيتا القسيم (راحة/انقباض): خطّا Z يقتربان والأكتين ينزلق فوق الميوسين — animate_contract", "blender", "muscle",
          ["svt-nerveux-sarcomere"]),
        C("تحويل الطاقة", "mechanism", "ATP ← رؤوس الميوسين ← عمل ميكانيكي + حرارة: موارد (هوائي، لا هوائي) لتجديد ATP", "remotion", "muscle",
          []),
    ],
    "facts": [
        F("F01", "تحلل جزيء ATP يُحرر نحو 30 كيلوجول لتشغيل رؤوس الميوسين", "≈30", "kJ/mol"),
        F("F02", "التقلص انزلاق لا تقصير: أطوال الأكتين والميوسين ثابتة، ويتغير طول القسيم فقط", None, None),
        F("F03", "يطلق Ca²⁺ من السرقة الشبكية شرط انزلاق الخيوط — الوسيط بين الكهرباء والميكانيكا", None, None),
        F("F04", "مصادر الطاقة: ATP الجاهز (قليل) ثم الفسفرة بالكرياتين ثم التنفس الخلوي (هوائي/لا هوائي)", None, None),
    ],
    "sections": [
        SEC("بنية العضلة وفوق بنيتها", "من العضلة إلى القسيم: حزم، ألياف بجهاز T وسرقة شبكية، قسيم بخطوط Z وخيوط أكتين وميوسين", ["البنية المتداخلة للعضلة"]),
        SEC("المفصل العصبي العضلي", "نهاية محركة، حويصلات ACh، شق، أثنات تحت عصبية: تحويل الرسالة العصبية إلى كمون عضلي", ["المفصل العصبي العضلي"]),
        SEC("آلية التقلص", "اقتران إثارة-تقلص: كمون ← Ca²⁺ ← انزلاق الأكتين/الميوسين بدورات رؤوس ممولة بـATP", ["انزلاق الخيوط"]),
        SEC("تدبير الطاقة", "رعشة وتترانية؛ مصادر تجديد ATP وراحة قسرية عند النفاد", ["تحويل الطاقة"]),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: ميكرو-محرّك حي", "intro", "remotion", 12,
          "ذراع رياضي ينقبض ثم تكبير خيالي حتى القسيم العضلي — رحلة من المتر إلى النانومتر",
          [], "زوم متدرج بمقياس ملوّن (m → µm → nm)"),
        S("S02", "هرم بنية العضلة", "structure", "hybrid", 55,
          "عضلة ← حزمة ← ليف (خلية عملاقة) ← ليفي ← قسيم بخطّي Z: تداخل متعاقب",
          ["svt-nerveux-sarcomere"], "مقاطع متتالية بتسميات مبررة؛ مقارنة بالخلية المألوفة"),
        S("S03", "المفصل العصبي العضلي", "mechanism", "blender", 65,
          "نهاية محركة بثلاث بصلات فوق ليف: حويصلات ACh تفرغ، جزيئات تعبر الشق، مستقبلات في الأثنات تتوهج",
          ["svt-nerveux-jonction-neuromusculaire"], "مورفينغ من الفصل الأول (نفس منطق المشبك)؛ بثق الأثنات"),
        S("S04", "اقتران إثارة-تقلص", "mechanism", "remotion", 45,
          "كمون الليف يدخل أنابيب T ← Ca²⁺ ينطلق من السرقة الشبكية ← التروبونين يكشف موقع الارتباط",
          [], "مخطط تدفق كهربائي → كيميائي → ميكانيكي"),
        S("S05", "انزلاق الخيوط", "mechanism", "blender", 75,
          "القسيم في وضعيتين: راحة (خطا Z متباعدان) وانقباض (اقتراب + انزلاق أكتين فوق ميوسين برؤوس تعمل)",
          ["svt-nerveux-sarcomere"], "تبديل --stage؛ animate_contract يبني التدرج؛ رؤوس كهرمانية تدور"),
        S("S06", "ATP: وقود الرؤوس", "data", "remotion", 45,
          "دورة رأس الميوسين: يرتبط، يُحرر طاقة ATP فيسحب، ينفصل بـATP جديد — و30 kJ لكل جزيء",
          [], "دورة دوّارة مع عدّاد طاقة؛ مصادر التجديد الثلاثة"),
        S("S07", "خلاصة الفصل", "recap", "remotion", 25,
          "سلسلة كاملة: رسالة عصبية ← مفصل ← Ca²⁺ ← انزلاق ← حركة + حرارة",
          [], "KineticText متسلسل؛ شاشة ختام"),
    ],
    "quiz": [
        Q("أثناء التقلص العضلي:",
          ["تقصر خيوط الأكتين والميوسين", "ينزلق الأكتين فوق الميوسين ويقصر القسيم فقط", "يتولد Ca²⁺ من الميتوكندريا", "يختفي خط Z"],
          1, "أطوال الخيوط ثابتة؛ الذي يتغير هو تراكبها فيقصر القسيم (نظرية الانزلاق)."),
        Q("دور Ca²⁺ في التقلص هو:",
          ["تفكيك ATP", "الارتباط بالتروبونين لكشف مواقع الارتباط على الأكتين", "توليد كمون العمل", "تثبيت الأستيل كولين"],
          1, "الكالسيوم يرتبط بالمركب التروبوني فيزاح التروبوميوسين: مواقع الارتباط تنكشف للرؤوس."),
        Q("يُفرز الناقل في المفصل العصبي العضلي وهو:",
          ["الأدرينالين", "الأستيل كولين", "السيروتونين", "الغابا"],
          1, "المفصل العصبي العضلي مشبك كوليني: ACh يُفرغ ويفتح قنوات صوديوم في الأثنات فينبعث كمون الليف."),
    ],
    "assets": {
        "recommended": ["svt-nerveux-sarcomere", "svt-nerveux-jonction-neuromusculaire",
                        "svt-nerveux-synapse"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن العضلة 'تقصر خيوطها'", "بل تنزلق"),
        M("الظن أن ATP يُخزَّن بكميات كبيرة", "تجديده مستمر من ثلاثة مصادر"),
    ],
    "references": [BOOK],
})

# ---- T4-C4 : régulation de la pression artérielle
T4.append({
    "id": "t4-c4-regulation-pression-arterielle",
    "lessonId": "SVT4SE-PRESSION-ARTERIELLE",
    "slug": "regulation-pression-arterielle",
    "theme": {"id": "t4", "title": {"fr": THEMES["t4"][0], "ar": THEMES["t4"][1]}},
    "chapter": {"number": 4, "pages": {"start": 227, "end": 248}},
    "title": {"fr": "La régulation de la pression artérielle",
              "ar": "تنظيم الضغط الدموي (الشرياني)"},
    "durationTargetSec": 420,
    "objectives": [
        "Définir la pression artérielle et indiquer les paramètres dont elle dépend",
        "Identifier l'innervation cardio-vasculaire",
        "Expliquer les mécanismes de régulation de la pression artérielle",
        "Adopter des règles d'hygiène pour préserver le système cardiovasculaire",
    ],
    "questions": [
        "ما الضغط الدموي وممّ يتحدد؟",
        "كيف يكتشف الجسم انحراف الضغط ومن يصحّحه؟",
        "ما الفرق بين التنظيم العصبي السريع والهرموني البطيء؟",
    ],
    "prerequisites": [
        "الدورة الدموية وبنية القلب والأوعية (سنة سابقة)",
        "منطق الرجوع السالب (المحور الأول)",
    ],
    "keyTerms": [
        K("الضغط الدموي", "Pression artérielle", "القوة التي يدفع بها الدم جدران الأوعية: يتحدد بحاصل الضرب القلبي في المقاومة المحيطية (PA = Qc × R)"),
        K("المنعكس الضاغط", "Baroréflexe", "تنظيم عصبي لحظي: مستقبلات ضاغطة (جيوب سباتية وقوس أبهري) ← مركز بصلي ← قلب وأوعية ← رجوع سالب"),
        K("المستقبلات الضاغطة", "Barorécepteurs", "نهايات حسية في جدران الشريان السباتي والأبهر تتحسس تمدد الجدار فترسل توتراً عصبياً متناسباً"),
        K("المركز القلبي الوعائي", "Centre cardiovasculaire bulbaire", "مراكز البصلة الدماغية: قلبي مثبط/منبه ووعائي مضيّق — يقارن مع القيمة المرجعية ويصحح"),
        K("الحاصل القلبي", "Débit cardiaque", "حجم الدم المدفوع في الدقيقة = التواتر × الحجم المقذوف: رافعة أولى للضغط"),
        K("المقاومة المحيطية", "Résistance périphérique", "تقبّض أو توسّع الشرينات: رافعة ثانية للضغط — تقبّض الأوعية يرفعه والتوسّع يخفضه"),
        K("الرجوع السالب", "Rétroaction négative", "انحراف الضغط عن المرجع يولّد تصحيحاً معاكساً يعيده: قلب حلقة مغلقة التنظيم"),
    ],
    "concepts": [
        C("محددات الضغط", "reasoning", "معادلة بصرية: PA = حاصل قلبي × مقاومة محيطية — كل رافعة بأداة تشريحية", "remotion", "cardio",
          ["svt-cardio-regulation-pression"]),
        C("حلقة المنعكس الضاغط", "regulation", "مستقبلات ← عصب حسي ← مركز بصلي ← عصبين محركين ← قلب وأوعية ← ضغط ← رجوع سالب", "remotion", "cardio",
          ["svt-cardio-regulation-pression"]),
        C("سيناريو الانحرافين", "process", "لوحان متقابلان: ارتفاع يُصحح بالتوسيع والإبطاء، وانخفاض بالتضييق والتسريع", "remotion", "cardio",
          ["svt-cardio-regulation-pression"]),
    ],
    "facts": [
        F("F01", "القيمة المرجعية للضغط الشرياني عند الراحة نحو 120/80 mmHg", "120/80", "mmHg"),
        F("F02", "التنظيم العصبي (منعكس ضاغط) لحظي (ثوانٍ)، والهرموني (ألدوستيرون/ADH) أبطأ ويتوسط في الحجم", None, None),
        F("F03", "يزيد تقبّض الشرينات من المقاومة المحيطية فيرتفع الضغط؛ ويخفضه التوسّع", None, None),
    ],
    "sections": [
        SEC("الضغط الدموي ومحدداته", "PA = Qc × R؛ قياسه السريري بالمقيض، قيم الانقباض والانبساط", ["محددات الضغط"]),
        SEC("التشريح العصبي القلبي الوعائي", "مستقبلات ضاغطة، أعصاب حسيّة (عصب هيرينغ/المبهم)، مركز بصلي، تعصيب ودّي ومبهم للقلب والأوعية", ["حلقة المنعكس الضاغط"]),
        SEC("آلية المنعكس الضاغط", "ارتفاع ← إيقاف القلب وتوسيع الأوعية؛ انخفاض ← تسريع القلب وتضييق الأوعية — في ثوانٍ", ["سيناريو الانحرافين"]),
        SEC("نظافة الجهاز القلبي الوعائي", "ملح، تبغ، خمول، سمنة، إجهاد: عوامل ارتفاع الضغط وسبل الوقاية", []),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: مقياس الضغط يقرأ 120/80", "intro", "remotion", 12,
          "جهاز قياس ينبض مع كل نبضة — ماذا تعني هذه الأرقام لجسمك؟",
          [], "CounterStat نبضي؛ سؤال معلق"),
        S("S02", "معادلة الضغط", "reasoning", "remotion", 45,
          "PA = الحاصل القلبي × المقاومة: كل حد بأداته (قلب، شرينات) وتأثيره",
          [], "معادلة مبنية بمكعبات؛ تحريك كل رافعة يغيّر القراءة"),
        S("S03", "حلقة المنعكس الضاغط", "regulation", "remotion", 80,
          "المخطط الكامل: جيوب سباتية ← عصب حسي ← مركز بصلي ← قلب/أوعية ← ضغط ← رجوع سالب مكسور المسار فوق الصناديق",
          ["svt-cardio-regulation-pression"], "بناء المخطط عقدة عقدة؛ وميض المسار مع اتجاه الإشارة"),
        S("S04", "سيناريو الارتفاع والانخفاض", "process", "remotion", 60,
          "لوحان: ارتفاع (وقوف مفاجئ/جهد) يُصحح بالتوسيع والإبطاء، وانخفاض (نزيف) بالتضييق والتسريع",
          ["svt-cardio-regulation-pression"], "مؤشر ضغط يتحرك والمصححات تُضيء تباعاً"),
        S("S05", "قلب ثلاثي الأبعاد في الحلقة", "structure", "blender", 35,
          "القلب بأذينيه وبطينيه داخل الحلقة: يتسارع ويتباطأ مع الأوامر",
          [], "بنّاء U1 build_heart_chambers؛ تواتر نبضي متغير"),
        S("S06", "نظافة قلبية وعائية", "application", "remotion", 40,
          "بطاقات عوامل الخطر (ملح/تبغ/خمول) مقابل عادات الوقاية — توصيات ملموسة",
          [], "ComparisonSplit؛ أيقونات يومية"),
        S("S07", "خلاصة الفصل", "recap", "remotion", 25,
          "نفس منطق التنظيم: مرجع + مستقبلات + مركز + مصححات + رجوع سالب — قلب الحلقة",
          [], "KineticText؛ شاشة ختام"),
    ],
    "quiz": [
        Q("يتحدد الضغط الشرياني بـ:",
          ["تواتر القلب فقط", "الحاصل القلبي والمقاومة المحيطية معاً", "حجم الدم فقط", "الأوعية فقط"],
          1, "PA = Qc × R: رافعتان — قلبية (تواتر وحجم مقذوف) وعائية (تقبّض الشرينات)."),
        Q("عند ارتفاع الضغط يثير المنعكس الضاغط:",
          ["تسريع القلب وتضييق الأوعية", "إبطاء القلب وتوسيع الأوعية", "إفراز الألدوستيرون فوراً", "إيقاف التنفس"],
          1, "التصحيح معاكس الانحراف: مبهم يبطئ وودّي يتراجع فتتوسع الأوعية ويعود الضغط للمرجع."),
        Q("مستقبلات الضغط تقع في:",
          ["جدران البطين", "الجيوب السباتية وقوس الأبهر", "الكبد", "النخاع الشوكي"],
          1, "البارومستقبلات في مواقع استراتيجية للأوعية الكبرى: السباتي والأبهري."),
    ],
    "assets": {
        "recommended": ["svt-cardio-regulation-pression"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن 'الضغط' حالة ثابتة", "إنه متغير خاضع لتصحيح مستمر"),
        M("خلط الأوردة بالشرينات في تحديد المقاومة المحيطية", "المقاومة تصنعها الشرينات بعضلاتها الملساء: تقبّضها يرفع الضغط وتوسّعها يخفضه"),
    ],
    "references": [BOOK],
})

# ---- T4-C5 : hygiène du système nerveux
T4.append({
    "id": "t4-c5-hygiene-systeme-nerveux",
    "lessonId": "SVT4SE-HYGIENE-NERVEUSE",
    "slug": "hygiene-systeme-nerveux",
    "theme": {"id": "t4", "title": {"fr": THEMES["t4"][0], "ar": THEMES["t4"][1]}},
    "chapter": {"number": 5, "pages": {"start": 249, "end": 263}},
    "title": {"fr": "L'hygiène du système nerveux", "ar": "نظافة الجهاز العصبي"},
    "durationTargetSec": 360,
    "objectives": [
        "Définir le stress",
        "Expliquer les mécanismes physiologiques mis en jeu dans le stress",
        "Définir la notion de drogue et indiquer les types de drogues et leurs effets",
        "Expliquer le mode d'action des drogues sur le système nerveux",
        "Dégager les mesures d'hygiène du système nerveux",
    ],
    "questions": [
        "ما الإجهاد (السترس) وما آثاره الفسيولوجية؟",
        "كيف تعمل المخدرات على المشبك؟",
        "ما قواعد حماية الجهاز العصبي؟",
    ],
    "prerequisites": [
        "المشبك الكيميائي والناقلات العصبية (الفصل الأول)",
    ],
    "keyTerms": [
        K("الإجهاد", "Stress", "استجابة الجسم لعامل ضاغط: تسلسل هرموني (كورتيزول/أدرينالين) يجهّز للكفاح أو الهرب — مضر عند التكرار"),
        K("المخدر", "Drogue", "مادة تعمل على الجهاز العصبي فتعدّل الوعي والإدراك والسلوك، ويؤدي تكرارها إلى التبعية (اعتماد)"),
        K("التبعية", "Dépendance", "حاجة قهرية للمادة (جسدية ونفسية) مع تحمّل متزايد: جرعة أكبر لنفس الأثر"),
        K("التحمّل", "Tolérance", "تراجع استجابة المشابك للمادة فيلجأ المتعاطي لجرعات أعلى — حلقة التدهور"),
        K("أعراض الانسحاب", "Sevrage", "اضطرابات جسدية ونفسية عند التوقف عن مادة أحدثت تبعية"),
        K("الناقل العصبي", "Neurotransmetteur", "جزيء مشبكي تعدّل المخدرات عمله: تقليد، أو منع إفراز، أو عرقلة الاسترداد"),
    ],
    "concepts": [
        C("السترس: تسلسل هرموني", "process", "محفّز ← الوطاء ← نخامية ← كظريات (كورتيزول) + أدرينالين: تعبئة طاقة تستنزف عند التكرار", "remotion", "hormone",
          []),
        C("المخدرات على المشبك", "mechanism", "مشبك بثلاث نقاط تأثير: تقليد الناقل، إغراق بالإفراج، عرقلة الاسترداد — مع متلألئ المخدر", "blender", "neuro",
          ["svt-nerveux-synapse"]),
        C("حلقة التبعية", "process", "تجربة ← لذة (مكافأة) ← تكرار ← تبعية وتحمل ← انسحاب ← جرعة أعلى: دوامة مغلقة", "remotion", "sante",
          []),
    ],
    "facts": [
        F("F01", "تعمل معظم المخدرات على المشابك: تقليد الناقلات أو إغراقها أو عرقلة استردادها", None, None),
        F("F02", "التبعية ظاهرة بيولوجية: تعديل دائم في دوائر المكافأة الدماغية لا مجرد 'ضعف إرادة'", None, None),
        F("F03", "الإجهاد المزمن يرفع الكورتيزول بصفة دائمة: ارتفاع ضغط، ضعف مناعة، اضطراب نوم", None, None, "medium"),
    ],
    "sections": [
        SEC("الإجهاد", "سلسلة هرمونية تكيفية؛ حادة نافعة ومزمنة مدمرة", ["السترس: تسلسل هرموني"]),
        SEC("المخدرات", "تعريف وأنواع (مثبطات، منشطات، مهلوسات) ومضارها الصحية والاجتماعية", ["المخدرات على المشبك"]),
        SEC("آلية العمل المشبكي", "نقاط التأثير الثلاث على الناقل العصبي ودوامة التبعية والانسحاب", ["حلقة التبعية"]),
        SEC("قواعد النظافة العصبية", "نوم منتظم، نشاط بدني، تدبير الإجهاد، اجتناب المواد، طلب المساعدة", []),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: امتحان الغد", "intro", "remotion", 12,
          "طالب قبل الامتحان: قلب متسارع وأيد باردة — هذا الإجهاد، فماذا يجري داخلياً؟",
          [], "لقطة واقعية؛ نبض متصاعد"),
        S("S02", "تسلسل الإجهاد الهرموني", "process", "remotion", 55,
          "محفّز ← وطاء ← نخامية (ACTH) ← الكظر (كورتيزول/أدرينالين): تعبئة غلوكوز وأكسجين",
          [], "محور هرموني متوهج؛ مقارنة الإجهاد الحاد بالمزمن"),
        S("S03", "المخدرات: تعريف وأنواع", "structure", "remotion", 40,
          "ثلاث عائلات (مثبطات/منشطات/مهلوسات) بأمثلة ومضار كل منها",
          [], "بطاقات مصنفة؛ أيقونات تحذير"),
        S("S04", "على المشبك: كيف تعمل؟", "mechanism", "blender", 65,
          "المشبك بوضعية الإفراغ تظهر عليه جزيئات مخدر: تقلّد الناقل أو تفرغه غمراً أو تسدّ استرداده",
          ["svt-nerveux-synapse"], "وضعية --stage exocytose؛ جزيئات المخدر بلون تحذيري مميز"),
        S("S05", "دوامة التبعية", "process", "remotion", 45,
          "حلقة مغلقة: لذة ← تكرار ← تحمل ← انسحاب ← جرعة أعلى — والدائرة تضيق",
          [], "دائرة تدور وتضيق بصرياً؛ CounterStat للجرعة"),
        S("S06", "قواعد الوقاية", "application", "remotion", 40,
          "نوم، رياضة، تدبير الإجهاد، رفض العرض الأول، طلب الدعم — قواعد عملية",
          [], "قائمة تفاعلية؛ رسالة ختامية إيجابية"),
        S("S07", "خلاصة المحور الرابع كاملاً", "recap", "remotion", 25,
          "من العصبون إلى المنعكس إلى العضلة إلى التنظيم إلى الحماية — خريطة المحور",
          [], "KineticText؛ دعوة للمحور الخامس"),
    ],
    "quiz": [
        Q("يعمل معظم المخدرات على الجهاز العصبي عبر:",
          ["تحطيم العصبونات مباشرة", "التدخل في عمل الناقلات العصبية بالمشبك", "رفع عدد الصبغيات", "منع تكوين الدبق"],
          1, "نقاط التأثير: تقليد الناقل أو تغيير إفرازه أو عرقلة استرداده — كلها مشبكية."),
        Q("التبعية (الاعتماد) تعني:",
          ["تعاطياً عرضياً في المناسبات", "حاجة قهرية للمادة مع تحمّل متزايد وأعراض انسحاب", "حساسية جلدية للمادة", "رفض المادة"],
          1, "التبعية ظاهرة بيولوجية-نفسية: جرعة أعلى لنفس الأثر واضطراب عند التوقف."),
        Q("الإجهاد المزمن يضر لأنه:",
          ["يرفع الكورتيزول بصفة دائمة ف يستنزف الجسم", "يقتل العصبونات في ثوانٍ", "يوقف القلب", "لا أثر له"],
          0, "التعبئة الهرمونية نافعة لحظياً؛ استمرارها يرفع الضغط ويضعف المناعة ويضطرب النوم."),
    ],
    "assets": {
        "recommended": ["svt-nerveux-synapse", "svt-nerveux-neurone"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن التبعية 'ضعف إرادة'", "إنها تعديل بيولوجي لدوائر المكافأة يحتاج علاجاً ودعماً"),
        M("الظن أن 'جرعة واحدة لن تضر'", "العرض الأول هو مدخل الدوامة"),
    ],
    "references": [BOOK],
})

# ================================================================ THÈME 5

T5 = []

# ---- T5-C1 : le soi et le non soi
T5.append({
    "id": "t5-c1-soi-non-soi",
    "lessonId": "SVT4SE-SOI-NON-SOI",
    "slug": "soi-non-soi",
    "theme": {"id": "t5", "title": {"fr": THEMES["t5"][0], "ar": THEMES["t5"][1]}},
    "chapter": {"number": 1, "pages": {"start": 266, "end": 281}},
    "title": {"fr": "Le soi et le non soi", "ar": "الذات واللاذات"},
    "durationTargetSec": 390,
    "objectives": [
        "Identifier les marqueurs moléculaires du soi au niveau des groupes sanguins",
        "Identifier les marqueurs du soi au niveau des tissus (CMH)",
        "Expliquer la compatibilité et l'incompatibilité lors des transfusions et des greffes",
    ],
    "questions": [
        "في ماذا تكمن التوافق بين الزمر الدموية؟",
        "ما الذي يمكّن جهاز المناعة من تمييز الذات من اللاذات؟",
    ],
    "prerequisites": [
        "مفهوم المستضد (من السنة السابقة)",
        "بنية الغشاء الهيولي وبروتيناته",
    ],
    "keyTerms": [
        K("الذات واللاذات", "Soi / non-soi", "كل جزيء يحمله الفرد ويتميز به عن غيره (ذات)، وكل جزيء غريب يثير استجابة مناعية (لاذات)"),
        K("الزمرة الدموية", "Groupe sanguin (ABO)", "مستضدات غشائية على الكريات الحمراء (A و/أو B) مع أجسام مضادة مضادة في المصل — أساس التوافق في النقل"),
        K("الراصّة", "Agglutinine", "جسم مضاد مصلي يرتبط بمستضد سطحي فيُحدث تلاصق الكريات (تراص): خطر النقل غير المتوافق"),
        K("مستضد التوافق النسيجي", "CMH (HLA)", "مجموعة جينات على الزوج 6 ترمّز غليكوبروتينات غشائية: CMH-I على كل الخلايا وCMH-II على الخلايا العارضة — بطاقة هوية الجسم"),
        K("الخلايا العارضة", "Cellules présentatrices", "بلعميات وغيرها تعرض ببتيدات غريبة على CMH-II لتنبه اللمفاويات T"),
        K("الواسم الذاتي", "Marqueur du soi", "كل جزيء غشائي يميز فرداً: زمر الدم وCMH — أساس رفض الطعوم"),
    ],
    "concepts": [
        C("زمر الدم ABO", "reasoning", "شبكة توافق: كريات بمستضداتها ومصل بأجسامه المضادة — خلايا ملونة تلتصق عند عدم التوافق", "remotion", "immunite",
          []),
        C("واسم الذات CMH", "structure", "خلية جسمية تحمل CMH-I بببتيد ذاتي مقابل خلية عارضة تحمل CMH-II بببتيد غريب — وجهان للهوية", "blender", "immunite",
          ["svt-immunite-marqueurs-soi"]),
        C("رفض الطعم", "reasoning", "طعم غريب الواسم يُعرف 'لاذاتاً' فتُهاجم خلاياه — بطاقة توافق المتبرع/المتلقي", "remotion", "immunite",
          ["svt-immunite-marqueurs-soi", "svt-immunite-bacterie"]),
    ],
    "facts": [
        F("F01", "زمرة الدم تُحدد بمستضدات A/B على الكريات الحمراء وأجسام مضادة مضادة في المصل", None, None),
        F("F02", "زمرة O معطية عامة (بلا مستضد A أو B) وAB متلقية عامة (بلا راصّات مضادة)", None, None),
        F("F03", "جينات CMH (نظام HLA) على الزوج الصبغي 6: CMH-I على جميع الخلايا وCMH-II على الخلايا المناعية العارضة", None, None),
        F("F04", "التوافق النسيجي شرط نجاح الطعم: تشابه الواسمات يخفف الرفض", None, None),
    ],
    "sections": [
        SEC("الزمر الدموية", "مستضدات سطحي وراصّات مصلية: قواعد التوافق ومخاطر التراص", ["زمر الدم ABO"]),
        SEC("واسم الذات النسيجي", "CMH من فئتين: أين يوجد كل منهما وماذا يعرض", ["واسم الذات CMH"]),
        SEC("الذات المعدّلة والطعوم", "خلية ذاتية مصابة تعرض ببتيداً غريباً على CMH-I؛ طعم غريب واسماته تثير الرفض", ["رفض الطعم"]),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: بطاقة هوية لكل خلية", "intro", "remotion", 12,
          "خلايا تمر عبر بوابة تفتيش تقرأ 'وثائقها' — مفهوم الذات بصرياً",
          [], "جسيمات واصفة؛ لقطة تفتيش"),
        S("S02", "زمر الدم: مستضدات وراصّات", "reasoning", "remotion", 60,
          "شبكة ABO: كل زمرة بمستضدات كرياتها وأجسامها المضادة؛ خلط غير متوافق ← تراص مرئي",
          [], "جدول تفاعلي؛ محاكاة تراص كريات ملونة"),
        S("S03", "واسم النسيج: CMH-I", "structure", "blender", 55,
          "خلية جسمية بجدارها تحمل جزيئات CMH-I مع ببتيد ذاتي أخضر — 'أنا منكم'",
          ["svt-immunite-marqueurs-soi"], "--kind self؛ دوران حول الخلية وتوهج الببتيد الذاتي"),
        S("S04", "الخلايا العارضة: CMH-II", "structure", "blender", 55,
          "بلعم بأقدام كاذبة يعرض ببتيداً ميكروبياً مرجانياً على CMH-II — 'انظروا ما وجدت'",
          ["svt-immunite-marqueurs-soi"], "--kind apc؛ قطع ميكروبة داخلية تُعرض"),
        S("S05", "تطبيق: رفض الطعم", "application", "remotion", 45,
          "طعم مختلف الواسمات يُهاجَم؛ لوحة توافق متبرع-متلقٍ تشبه توافق الزمر",
          ["svt-immunite-marqueurs-soi"], "ComparisonSplit قبل/بعد الطعم؛ بطاقة تشابه HLA"),
        S("S06", "خلاصة الفصل", "recap", "remotion", 25,
          "ذاتان للهوية: واسم دموي (كريات) وواسم نسيجي (كل الخلايا) — بهما تُقرأ اللاذات",
          [], "KineticText؛ شاشة ختام"),
    ],
    "quiz": [
        Q("فرد الزمرة A يحمل في مصله:",
          ["أجساماً مضادة anti-B", "أجساماً مضادة anti-A", "لا أجسام مضادة", "anti-A وanti-B معاً"],
          0, "قاعدة ABO: الأجسام المضادة ضد ما لا يملكه الفرد: زمرة A ← مصل فيه anti-B فقط."),
        Q("يوجد CMH-II أساساً على:",
          ["كل خلايا الجسم", "الخلايا المناعية العارضة (كالبلعميات)", "الكريات الحمراء", "الصفيحات"],
          1, "CMH-I عام على كل الخلايا؛ أما CMH-II فعلى الخلايا العارضة المختصة بتنبيه اللمفاويات T."),
        Q("سبب رفض الطعم هو:",
          ["سموم يفرزها الطعم", "اختلاف واسمات CMH بين المتبرع والمتلقي", "خلو الطعم من الأوعية", "برودة الطعم"],
          1, "واسمات المتبرع 'لاذات' بالنسبة للمتلقي فتُهاجم خلايا الطعم — لذا يُبحث عن أكبر تشابه HLA."),
    ],
    "assets": {
        "recommended": ["svt-immunite-marqueurs-soi", "svt-immunite-vue-generale",
                        "svt-immunite-macrophage", "svt-immunite-bacterie"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن الزمرة O تتبرع للجميع 'بلا شروط'", "عوامل أخرى (Rh) تُحسب"),
        M("خلط CMH-I بالزمرة الدموية", "الأول واسم نسيجي على كل خلايا الجسم والثاني مستضدات خاصة بالكريات الحمراء فقط"),
    ],
    "references": [BOOK],
})

# ---- T5-C2 : les acteurs de l'immunité spécifique
T5.append({
    "id": "t5-c2-acteurs-immunite-specifique",
    "lessonId": "SVT4SE-ACTEURS-IMMUNITE",
    "slug": "acteurs-immunite-specifique",
    "theme": {"id": "t5", "title": {"fr": THEMES["t5"][0], "ar": THEMES["t5"][1]}},
    "chapter": {"number": 2, "pages": {"start": 282, "end": 305}},
    "title": {"fr": "Les acteurs de l'immunité spécifique",
              "ar": "فعلة المناعة النوعية"},
    "durationTargetSec": 420,
    "objectives": [
        "Indiquer les propriétés de l'immunité spécifique",
        "Identifier la nature de la réaction immunitaire",
        "Identifier les cellules, les molécules et les organes de l'immunité spécifique",
        "Décrire la structure de l'anticorps et dégager sa fonction",
    ],
    "questions": [
        "ما الذي يميز الاستجابة النوعية عن الطبيعية؟",
        "من هم الفعلة الخلويون والجزيئيون؟",
        "كيف يبنى الجسم المضاد وكيف يعمل؟",
    ],
    "prerequisites": [
        "الذات واللاذات ومستضدات التوافق (الفصل الأول)",
        "المناعة الطبيعية والبلعمة (سنة سابقة)",
    ],
    "keyTerms": [
        K("اللمفاوية B", "Lymphocyte B", "خلية مناعية تحمل مستقبلات BCR على هيئة جسم مضاد مُثبَّت؛ تنشط فتتحول إلى بلازموسيت مفرز للأجسام المضادة"),
        K("اللمفاوية T", "Lymphocyte T (T4/T8)", "خلايا تربطها مستقبلات TCR: T4 منظمة تفرز إنترلوكينات، وT8 قاتلة تُذيب الخلايا المصابة بالبرفورين"),
        K("الجسم المضاد", "Anticorps (immunoglobuline)", "بروتين على شكل Y: ذراعان متغيران يحديدان المستضد (موقعا ارتباط) وساق Fc — تفرزه البلازموسيتات"),
        K("البلازموسيت", "Plasmocyte", "خلية مفرزة عملاقة تنتج آلاف الأجسام المضادة النوعية ضد مستضد واحد"),
        K("المحدد المستضدي", "Épitope (déterminant antigénique)", "الجزء من المستضد الذي يتعرف عليه الجسم المضاد/المستقبل تحديداً"),
        K("الإنترلوكينات", "Interleukines", "رسائل كيميائية (هرمونات المناعة) تتبادلها الخلايا المناعية للتنسيق والتكاثر"),
        K("العقدة اللمفية", "Ganglion lymphatique", "عضو لمفي تُرشَّح فيه اللمفاوية وتنشأ فيه الاستجابات: قشرة بجريبات ونخاع وأوعية واردة وصادرة"),
        K("الذاكرة المناعية", "Mémoire immunitaire", "لمفاويات ذاكرة تبقى بعد العدوى الأولى: استجابة ثانية أسرع وأقوى — أساس التلقيح"),
    ],
    "concepts": [
        C("خصائص النوعية", "reasoning", "مقارنة عمودين: طبيعية (عامة وفورية) مقابل نوعية (نوعية وبطيئة أول مرة وذاكرة)", "remotion", "immunite",
          ["svt-immunite-vue-generale"]),
        C("معرض الفعلة", "structure", "لوحة الفعلة: LB وLT4 وLT8 والبلازموسيت والبلعم والعقدة والإنترلوكين والأجسام المضادة", "blender", "immunite",
          ["svt-immunite-lymphocyte-b", "svt-immunite-lymphocyte-t", "svt-immunite-anticorps",
           "svt-immunite-ganglion", "svt-immunite-macrophage"]),
        C("بنية الجسم المضاد", "structure", "IgG على شكل Y: سلسلتان ثقيلتان وخفيفتان، مفصل، وموقعا ارتباط متوهجان", "blender", "immunite",
          ["svt-immunite-anticorps"]),
        C("نوعية الارتباط", "mechanism", "محدد مستضدي يطابق موقع الارتباط كمفتاح وقفل: تكامل جزيئي ثلاثي الأبعاد", "hybrid", "immunite",
          ["svt-immunite-anticorps", "svt-cellule-enzyme"]),
    ],
    "facts": [
        F("F01", "للجسم المضاد IgG موقعا ارتباط متماثلان على الذراعين يطابقان المحدد المستضدي", None, None),
        F("F02", "اللمفاوية T4 تُعدّ الخلية المحورية: بلا إنترلوكيناتها لا تنشط مسارا المناعة الخلطي والخلووي", None, None),
        F("F03", "تقع الاستجابة النوعية في الأعضاء اللمفية المحيطية (كالعقد) حيث تلتقي الفعلة بالمستضد", None, None),
        F("F04", "اللمفاويات ذاكرة تمنح استجابة ثانية أسرع وأشد — مبدأ التلقيح", None, None),
    ],
    "sections": [
        SEC("خصائص الاستجابة النوعية", "النوعية والذاكرة والتمييز الذات/اللاذات — مقارنة بالطبيعية", ["خصائص النوعية"]),
        SEC("الفعلة الخلويون", "LB وLT (المساعدة والقاتلة) والبلازموسيت والبلعم: أدوار متكاملة", ["معرض الفعلة"]),
        SEC("الفعلة الجزيئيون", "الجسم المضاد بنية ووظيفة، والإنترلوكينات رسائل التنسيق", ["بنية الجسم المضاد"]),
        SEC("الأعضاء اللمفية", "العقدة اللمفية بنية وأدوار: الترشيح والتنشيط والتكاثر", ["معرض الفعلة"]),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: جيش بذاكرة", "intro", "remotion", 12,
          "لقاح واحد في الطفولة يحمي عمراً كاملاً — من يذكر الفيروس؟",
          [], "حُقنة تتلألأ؛ سؤال الذاكرة"),
        S("S02", "طبيعية مقابل نوعية", "reasoning", "remotion", 45,
          "عمودان: حاجز وبلعمة فورية عامة، مقابل فعلة نوعية بطيئة أول مرة ثم صاروخية ثانياً",
          ["svt-immunite-vue-generale"], "ComparisonSplit بمنحنى زمني للاستجابتين"),
        S("S03", "معرض الفعلة", "structure", "blender", 80,
          "جولة معرض: LB بمستقبلاته، LT4 وLT8، البلعم، ثم العقدة اللمفية مسرحاً للاستجابة",
          ["svt-immunite-lymphocyte-b", "svt-immunite-lymphocyte-t",
           "svt-immunite-macrophage", "svt-immunite-ganglion"],
          "تقديم ثلاثي الأبعاد لكل فاعل ببطاقة اسم ودور؛ انتقال للعقدة كمسرح"),
        S("S04", "تشريح الجسم المضاد", "structure", "blender", 65,
          "IgG على شكل Y: ساق وسلسلتان خفيفتان ومفصل وموقعا ارتباط متوهجان — تفكيك الأجزاء",
          ["svt-immunite-anticorps"], "دوران وتفكيك تسمية الأجزاء؛ توهج موقعي الارتباط"),
        S("S05", "المفتاح والقفل: النوعية", "mechanism", "hybrid", 45,
          "محدد مستضدي ثلاثي الأبعاد يستقر في موقع ارتباط متمم: تكامل هندسي",
          ["svt-immunite-anticorps"], "استعارة مفتاح/قفل ثم نموذج جزيئي حقيقي"),
        S("S06", "تطبيق: اختبار تفاعل المستضد-الجسم المضاد", "application", "remotion", 40,
          "ترسب حلقي أو وميض مناعي: كيف تُستعمل النوعية مخبرياً للكشف",
          [], "مخطط اختبار مخبري بمراحل"),
        S("S07", "خلاصة الفصل", "recap", "remotion", 25,
          "بطاقات الفعلة مصنفة: خلايا/جزيئات/أعضاء + خاصيتا النوعية والذاكرة",
          [], "KineticText؛ شاشة ختام"),
    ],
    "quiz": [
        Q("تتحول اللمفاوية B المنشطة إلى:",
          ["لمفاوية T", "بلازموسيت مفرز للأجسام المضادة", "بلعم كبير", "خلايا ذاكرة فقط"],
          1, "التنشيط يبسط LB إلى بلازموسيت مصنع أجسام مضادة (مع حفظ فرع ذاكرة)."),
        Q("يمثل ذراعا الجسم المضاد المتغيران:",
          ["ساق Fc", "موقعي ارتباط المستضد", "مستقبلات CMH", "قنوات أيونية"],
          1, "طرفا الذراعين يحملان المنطقة المتغيرة V التي تطابق المحدد المستضدي."),
        Q("الإنترلوكينات هي:",
          ["أجسام مضادة صغيرة", "رسائل بروتينية بين خلايا المناعة", "سموم بكتيرية", "خلايا لمفية"],
          1, "تفرزها خصوصاً LT4 لتنشيط وتكثير بقية الفعلة — 'هرمونات المناعة'."),
    ],
    "assets": {
        "recommended": ["svt-immunite-lymphocyte-b", "svt-immunite-lymphocyte-t",
                        "svt-immunite-anticorps", "svt-immunite-macrophage",
                        "svt-immunite-ganglion", "svt-immunite-vue-generale"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن الأجسام المضادة 'تقتل' المستضد مباشرة", "إنها تحيّده وتُعلّمه للبلعمة (opsonisation)"),
        M("خلط اللمفاوية T4 باللمفاوية T8", "T4 منظمة تفرز إنترلوكينات وT8 قاتلة تُذيب بالبرفورين — ومستقبلهما CD4 وCD8 على الترتيب"),
    ],
    "references": [BOOK],
})

# ---- T5-C3 : déroulement de la réponse immunitaire
T5.append({
    "id": "t5-c3-deroulement-reponse-immunitaire",
    "lessonId": "SVT4SE-REPONSE-IMMUNITAIRE",
    "slug": "deroulement-reponse-immunitaire",
    "theme": {"id": "t5", "title": {"fr": THEMES["t5"][0], "ar": THEMES["t5"][1]}},
    "chapter": {"number": 3, "pages": {"start": 306, "end": 326}},
    "title": {"fr": "Le déroulement de la réponse immunitaire spécifique",
              "ar": "سير الاستجابة المناعية النوعية"},
    "durationTargetSec": 450,
    "objectives": [
        "Décrire le déroulement de la réponse immunitaire spécifique",
        "Expliquer les mécanismes mis en jeu lors des différentes phases de la réponse",
        "Préciser le rôle pivot de la coopération cellulaire (LT4, interleukines) dans le déclenchement des deux voies",
    ],
    "questions": [
        "كيف تتضافر الفعلة من التقاط المستضد إلى القضاء عليه؟",
        "ما الفرق بين المسارين الخلطي والخلووي؟",
        "كيف يعمل التلقيح على نفس المنطق؟",
    ],
    "prerequisites": [
        "الفعلة وخصائص النوعية (الفصل الثاني)",
        "الذات واللاذات وCMH (الفصل الأول)",
    ],
    "keyTerms": [
        K("التعريف بالحالة", "Présentation de l'antigène", "البلعم يبتلع المستضد ويعرض ببتيداته على CMH-II لتنبيه LT4 النوعية"),
        K("اللمفاوية T4 المنظمة", "LT4 auxiliaire (helper)", "تنشط بالتعريف فتفرز إنترلوكينات تحفز LB وLT8: مفتاح تشغيل المسارين"),
        K("المسار الخلطي", "Voie humorale", "LB ← بلازموسيت ← أجسام مضادة متداولة تحيّد المستضدات الحرة وتشكّل معقدات مناعية"),
        K("المسار الخلووي", "Voie cellulaire", "LT8 ← قاتلة مفعّلة تميّز الخلية المصابة عبر CMH-I وتُذيبها بالبرفورين (ثقوب ليتية)"),
        K("التعاون الخلوي", "Coopération cellulaire", "تنسيق البلعم وLT4 وLB وLT8 بالإنترلوكينات: لا استجابة بدونه"),
        K("المعقد المناعي", "Complexe immun", "ارتباط أجسام مضادة بمستضدات: تحييد، ترسيب، وتسهيل البلعمة"),
        K("التلقيح", "Vaccination", "حقن مستضد غير ممرض (مُوهَّن أو أناتوكسين): استجابة أولى + ذاكرة — استجابة ثانية سريعة عند العدوى الحقيقية"),
    ],
    "concepts": [
        C("تعاون فعلة الاستجابة", "process", "مخطط المسارين: بلعم عارض ← LT4 محورية ← LB/بلازموسيت/أجسام مضادة + LT8/برفورين/تحلل", "remotion", "immunite",
          ["svt-immunite-reponse-deux-voies"]),
        C("الحياد والمعقد المناعي", "mechanism", "جسم مضاد يطوّق مستضداً حراً: تحييد ثم بلعمة للمعقد", "blender", "immunite",
          ["svt-immunite-anticorps", "svt-immunite-phagocytose"]),
        C("التحلل بالبرفورين", "mechanism", "LTc تلتصق بخلية مصابة وتغرز بروتينات مثقّبة: ماء يدخل ← انفجار الخلية", "blender", "immunite",
          ["svt-immunite-lymphocyte-t"]),
        C("التلقيح والذاكرة", "application", "منحنى استجابتين: أولى بطيئة وضعيفة وثانية فورية قوية بفضل لمفاويات الذاكرة", "remotion", "immunite",
          ["svt-immunite-reponse-deux-voies"]),
    ],
    "facts": [
        F("F01", "لا تنطلق الاستجابة النوعية إلا بعد التعريف بالمستضد عبر CMH-II وتنشيط LT4", None, None),
        F("F02", "تتولى الأجسام المضادة المستضدات الحرة، واللمفاويات القاتلة الخلايا المصابة — تكامل مسارين", None, None),
        F("F03", "البرفورين يَعقِد قنوات في غشاء الهدف: دخول الماء وتحلله", None, None),
        F("F04", "التلقيح لا يعطي مناعة جاهزة بل ذاكرة: الأجسام المضادة تُقاس بعد أيام من الجرعة", None, None),
    ],
    "sections": [
        SEC("مرحلة التعريف والتنشيط", "البلعمة والعرض على CMH-II، ارتباط TCR لـLT4، وإفراز الإنترلوكينات", ["تعاون فعلة الاستجابة"]),
        SEC("المسار الخلطي", "تكثير LB ← بلازموسيتات ← أجسام مضادة ← حياد ومعقدات مناعية", ["الحياد والمعقد المناعي"]),
        SEC("المسار الخلووي", "تكثير LT8 ← قاتلة ← تعرف على CMH-I للخلية المصابة ← تحلل بالبرفورين", ["التحلل بالبرفورين"]),
        SEC("التلقيح", "استغلال الذاكرة وقائياً: مستضد غير ممرض يستدعي استجابة أولى ويخزن ذاكرة جاهزة", ["التلقيح والذاكرة"]),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: إنذار في العقدة", "intro", "remotion", 12,
          "جرح صغير ومستضدات تنساب نحو عقدة لمفية تتوهج — بدء العد التنازلي",
          [], "جريان جسيمات؛ توهج العقدة"),
        S("S02", "التعريف: البلعم يعرض الغنيمة", "process", "blender", 60,
          "بلعم يبتلع ميكروباً (مشهد البلعمة) ثم يعرض ببتيداته على CMH-II",
          ["svt-immunite-phagocytose", "svt-immunite-marqueurs-soi"],
          "وضعيات البلعمة الأربع ثم مقطع العرض بالببتيد المرجاني"),
        S("S03", "LT4: قائد الأوركسترا", "process", "blender", 50,
          "LT4 ترتبط بالعرض فتنشط وتتعدد وتفرز إنترلوكينات كهرمانية تنتشر",
          ["svt-immunite-lymphocyte-t"], "حلقات إنترلوكين تتسع؛ نبض تكاثر"),
        S("S04", "المخطط الكامل للمسارين", "process", "remotion", 85,
          "المخطط التوليفي: بلعم ← LT4 ← مسار خلطي (LB/بلازموسيت/أجسام مضادة) ومسار خلووي (LT8/تحلل) نحو الخلية المصابة",
          ["svt-immunite-reponse-deux-voies"], "بناء تدريجي للمخطط؛ تلوين المسارين"),
        S("S05", "الحياد الخلطي عن قرب", "mechanism", "blender", 50,
          "أجسام مضادة تطوّق مستضدات حرة وتلصقها بمعقدات مناعية تُبتلع",
          ["svt-immunite-anticorps"], "حركة Y على مستضد متعدد المواقع؛ بلعمة المعقد"),
        S("S06", "التحلل الخلووي عن قرب", "mechanism", "blender", 50,
          "LTc تلتصق بخلية مصابة وتغرز البرفورين: ثقوب تُدخل الماء فتنفجر",
          ["svt-immunite-lymphocyte-t"], "تكبير الثقوب؛ مقارنة قبل/بعد الانفجار"),
        S("S07", "التلقيح: استباق بالذاكرة", "application", "remotion", 55,
          "منحنى الأجسام المضادة بعد جرعتين: أولى بطيئة، ثانية صاروخية — ذاكرة جاهزة قبل العدوى",
          ["svt-immunite-reponse-deux-voies"], "LineChart لمنحنيين؛ بطاقة الذاكرة"),
        S("S08", "خلاصة الفصل", "recap", "remotion", 25,
          "خط زمني للاستجابة: تعريف ← تعاون ← مساران ← صفاء وذاكرة",
          [], "KineticText؛ شاشة ختام"),
    ],
    "quiz": [
        Q("تُعرض ببتيدات المستضد للـLT4 على:",
          ["CMH-I لخلية مصابة", "CMH-II لخلية عارضة", "الزمرة الدموية", "مستقبل BCR"],
          1, "الخلايا العارضة تعرض على CMH-II — وهذا ما يربطه مستقبل TCR لـLT4."),
        Q("يتولى المسار الخلطي القضاء على:",
          ["الخلايا المصابة بالفيروس", "المستضدات الحرة المتداولة", "الخلايا السرطانية", "الطعوم"],
          1, "الأجسام المضادة المتداولة تحيّد المستضدات الحرة؛ أما الخلايا المصابة فشأن المسار الخلووي."),
        Q("جوهر التلقيح هو:",
          ["إعطاء مناعة جاهزة بالأجسام المضادة (مصلة)", "تحفيز استجابة أولى تخلق ذاكرة", "قتل الميكروبات مباشرة", "إضعاف المريض"],
          1, "اللقاح مستضد غير ممرض: استجابة أولى + لمفاويات ذاكرة = استجابة ثانية سريعة عند العدوى الحقيقية (المصل وحده مناعة جاهزة مؤقتة)."),
    ],
    "assets": {
        "recommended": ["svt-immunite-reponse-deux-voies", "svt-immunite-phagocytose",
                        "svt-immunite-lymphocyte-t", "svt-immunite-lymphocyte-b",
                        "svt-immunite-anticorps", "svt-immunite-marqueurs-soi"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن المصل والتلقيح شيء واحد", "المصل مناعة جاهزة مؤقتة والتلقيح ذاكرة دائمة"),
        M("الظن أن الأجسام المضادة تُذيب الخلايا", "ذاك وظيفة LTc بالبرفورين"),
    ],
    "references": [BOOK],
})

# ---- T5-C4 : dysfonctionnement du système immunitaire
T5.append({
    "id": "t5-c4-dysfonctionnement-immunitaire",
    "lessonId": "SVT4SE-DYSFONCTIONNEMENT",
    "slug": "dysfonctionnement-immunitaire",
    "theme": {"id": "t5", "title": {"fr": THEMES["t5"][0], "ar": THEMES["t5"][1]}},
    "chapter": {"number": 4, "pages": {"start": 327, "end": 339}},
    "title": {"fr": "Le dysfonctionnement du système immunitaire",
              "ar": "اختلال جهاز المناعة"},
    "durationTargetSec": 420,
    "objectives": [
        "Définir l'allergie et l'allergène",
        "Reconnaître les caractères d'une réaction allergique",
        "Expliquer le mécanisme de l'allergie",
        "Identifier l'agent de la maladie du SIDA et expliquer son mode d'action",
        "Reconnaître modes de contagion du SIDA et mesures de prévention",
    ],
    "questions": [
        "لماذا يهاجم الجسمُ موادَّ غير مؤذية (الحساسية)؟",
        "كيف يدمر VIH جهاز المناعة نفسه؟",
        "كيف نحمي أنفسنا من SIDA؟",
    ],
    "prerequisites": [
        "سير الاستجابة النوعية (الفصل الثالث)",
        "بنية الجسم المضاد (IgE واحدة من غلوبوليناته)",
    ],
    "keyTerms": [
        K("المؤرج", "Allergène", "مستضد غير مؤذٍ يثير استجابة مفرطة: طلع، غبار، أغذية، بنسلين، لسعات"),
        K("الرجعية (الحساسية)", "Allergie (hypersensibilité)", "استجابة مناعية مفرطة ضد مؤرج: تحسيس أول ثم رجعية عند التماس الثاني — IgE وخلايا الصواري"),
        K("خلايا الصواري", "Mastocytes", "خلايا نسيجية تحمل مستقبلات IgE؛ عند تجسيس المؤرج لها تُفرغ حويصلاتها حوامل الهيستامين"),
        K("الهيستامين", "Histamine", "وسيط الرجعية: توسيع أوعية، تقلص عضلات ملساء، حكة — منه أعراض الحساسية (وصدمة التأرج)"),
        K("VIH", "VIH (virus de l'immunodéficience humaine)", "فيروس رجعي يهاجم LT4 والبلعميات عبر مستقبل CD4: ARN ← ADN بالمستنسخة العكسية ← بروفيروس متكامل"),
        K("المصلانية", "Séropositivité", "وجود أجسام مضادة مضادة للـVIH في المصل: حامل قد يبقى سليماً سنوات قبل SIDA"),
        K("SIDA", "SIDA (syndrome d'immunodéficience acquise)", "انهيار المناعة بفناء LT4: أمراض انتهازية تقتل المصاب"),
        K("الأمراض الإنهزامية", "Maladies opportunistes", "إصابات يصدها الجسم السليم عادة وتفتك عند المنهار مناعياً"),
    ],
    "concepts": [
        C("آلية الرجعية", "process", "لوحتان: تماس أول (تحسيس: LB ← بلازموسيت IgE ← خلايا صواري محسسة) وتماس ثانٍ (تجسيس ← إفراغ هيستامين ← أعراض)", "remotion", "immunite",
          ["svt-immunite-anticorps"]),
        C("دورة VIH", "process", "تسع محطات حول LT4: تثبت CD4 ← دخول ← نسخ عكسي ← تكامل بروفيروس ← نسخ وترجمة ← تجميع ← تبرعم", "remotion", "immunite",
          ["svt-immunite-cycle-vih", "svt-immunite-virus"]),
        C("انهيار المناعة", "data", "منحنى LT4 الزمنية: سنوات هدوء ثم انحدار نحو الصفر وتفشي الأمراض الإنهزامية", "remotion", "immunite",
          ["svt-immunite-reponse-deux-voies"]),
        C("الوقاية", "application", "بطاقات سلوكية: واقٍ، سرنجات معقمة، فحص الدم، عدم تبادل أمشاط الحلاقة — وحدود اللقاح", "remotion", "sante",
          ["svt-immunite-cycle-vih"]),
    ],
    "facts": [
        F("F01", "VIH فيروس رجعي: ARN يُنسخ إلى ADN بالمستنسخة العكسية ثم يتكامل كبروفيروس في ADN الخلية", None, None),
        F("F02", "يستهدف VIH الخلايا الحاملة CD4: LT4 والبلعميات — أي قادة الاستجابة أنفسهم", None, None),
        F("F03", "انتقال VIH: علاقات جنسية، سرنجات ملوثة، دم منقول، من الأم إلى الجنين", None, None),
        F("F04", "المصاب مصلاني قد يبقى حاملاً سليماً سنوات قبل ظهور SIDA — الفحص وحده يكشف", None, None),
        F("F05", "الرجعية فورية النشوء عند التماس الثاني: إفراغ هيستامين في غضون دقائق", None, None),
    ],
    "sections": [
        SEC("الرجعية (الحساسية)", "تحسيس أول بصمت ثم انفجار عند الثاني: IgE وخلايا الصواري والهيستامين", ["آلية الرجعية"]),
        SEC("VIH: بنية واستهداف", "فيروس رجعي بغلاف وقفيصة وARN مزدوج ومستنسخة عكسية؛ يستهدف CD4", ["دورة VIH"]),
        SEC("دورة التكاثر والانهيار", "من التثبت إلى التبرعم؛ فناء تدريجي لـLT4 حتى SIDA والأمراض الإنهزامية", ["دورة VIH", "انهيار المناعة"]),
        SEC("الانتقال والوقاية", "مسالك العدوى الأربعة وحواجزها؛ التضامن مع المصابين ومحاربة التمييز", ["الوقاية"]),
    ],
    "scenePlan": [
        S("S01", "افتتاحية: جهاز يخطئ الهدف", "intro", "remotion", 12,
          "لقطة لسعة نحلة ثم تورّم مقلق — حين يستهدف الدفاعُ ما لا يستحق",
          [], "مؤثرات تورم؛ سؤال معلق"),
        S("S02", "التحسيس: التماس الأول", "process", "remotion", 55,
          "مؤرج أول: LB تتحول لبلازموسيت IgE تحسّس خلايا الصواري بتسليحها بالمستقبلات — هدوء تام",
          ["svt-immunite-anticorps"], "مخطط تماس أول بصمت؛ عدّاد IgE"),
        S("S03", "الرجعية: التماس الثاني", "process", "remotion", 55,
          "مؤرج ثانٍ يجسّ اثنتين من IgE على صارية: إفراغ الهيستامين وأعراضه وصدمة التأرج",
          [], "انفجار حويصلات؛ أيقونات أعراض (احمرار/ضيق)"),
        S("S04", "VIH: بنية فيروس هدفه الدفاع", "structure", "blender", 50,
          "فيروس مغلف بأشواك gp120 وARN مزدوج ومستنسخة عكسية — وبجانبه LT4 بمستقبل CD4",
          ["svt-immunite-virus"], "دوران الفيروس؛ تقريب على gp120/CD4"),
        S("S05", "دورة VIH الكاملة", "process", "remotion", 85,
          "تسع محطات مرقمة حول LT4 من التثبت إلى التبرعم والانتشار — دورة الكتاب كاملة",
          ["svt-immunite-cycle-vih"], "مسار رقمي متحرك؛ توهج البروفيروس داخل النواة"),
        S("S06", "انهيار LT4 نحو SIDA", "data", "remotion", 55,
          "منحنى زمني: LT4 تهبط على سنوات، أجسام مضادة ترتفع ثم تشهد هي الأخرى الانهيار، وأمراض انتهازية تظهر",
          ["svt-immunite-reponse-deux-voies"], "LineChart متعدد؛ شريط زمني بالسنوات"),
        S("S07", "الوقاية والتضامن", "application", "remotion", 45,
          "بطاقات مسالك العدوى وحواجزها الأربعة؛ رسالة: المصاب مواطن لا خطر — التمييز هو الخطر",
          ["svt-immunite-cycle-vih"], "أيقونات حماية؛ رسالة ختامية إنسانية"),
        S("S08", "خلاصة الكتاب كاملاً", "recap", "remotion", 30,
          "من الذات واللاذات إلى الفعلة إلى السير إلى الاختلال — خريطة المحور الخامس والكتاب",
          [], "KineticText متدرج؛ شاشة ختام كبرى"),
    ],
    "quiz": [
        Q("يلعب الهيستامين في الرجعية دور:",
          ["جسم مضاد حيادي", "وسيط يفرغ من خلايا الصواري فيحدث الأعراض", "مستضد ممرض", "إنترلوكين منظمة"],
          1, "تجسيس المؤرج لخلايا الصواري المحسسة ← إفراغ الهيستامين ← توسع أوعية وأعراض الرجعية."),
        Q("يستهدف VIH أساساً:",
          ["الكريات الحمراء", "اللمفاويات T4 الحاملة CD4", "العصبونات", "خلايا الكبد"],
          1, "بروتين gp120 يرتبط بـCD4 على LT4 والبلعميات: تدمير القادة المناعيين أنفسهم."),
        Q("لا ينتقل VIH عبر:",
          ["العلاقات الجنسية غير المحمية", "السرنجات المشتركة", "المصافحة والمعانسة العادية", "من الأم الحاملة إلى جنينها"],
          2, "العدوى بالسوائل (دم، إفرازات جنسيّة، حليب/مشيمة) — المعاملة اليومية آمنة والتمييز ظلم."),
    ],
    "assets": {
        "recommended": ["svt-immunite-cycle-vih", "svt-immunite-virus",
                        "svt-immunite-anticorps", "svt-immunite-reponse-deux-voies",
                        "svt-immunite-vue-generale", "svt-cellule-synthese-proteines"],
        "gaps": [],
    },
    "misconceptions": [
        M("الظن أن الحساسية 'ضعف مناعة'", "بل استجابة مفرطة غير موجهة"),
        M("الظن أن المصاب بالVIH مريض SIDA فوراً", "الحامل السليم قد يمضي سنوات"),
        M("الاعتقاد بانتقال VIH بالمصافحة أو الحشرات", "مستحيل علمياً"),
    ],
    "references": [BOOK],
})

ALL_CHAPTERS = T1 + T2 + T3 + T4 + T5


# ------------------------------------------------------------ programme

def build_programme():
    themes_out = []
    for tid, (fr, ar) in THEMES.items():
        chapters = [c for c in ALL_CHAPTERS if c["theme"]["id"] == tid]
        themes_out.append({
            "id": tid,
            "title": {"fr": fr, "ar": ar},
            "chapters": [{
                "id": c["id"], "slug": c["slug"],
                "title": c["title"],
                "chapter": c["chapter"]["number"] or 1,
                "pages": c["chapter"]["pages"],
                "durationTargetSec": c["durationTargetSec"],
                "assetsRecommended": c["assets"]["recommended"],
                "file": f"chapters/{c['id']}.json",
            } for c in chapters],
        })
    return {
        "$comment": "INDEX du programme — généré par scripts/eduai_v26_curriculum.py · "
                    "التحقق: python scripts/curriculum.py validate",
        "curriculum": "SVT 4ème Sciences expérimentales (Tunisie)",
        "book": BOOK,
        "generated": HARVEST,
        "language": {"teaching": "ar", "source": "fr"},
        "counts": {
            "themes": len(themes_out),
            "chapters": len(ALL_CHAPTERS),
            "keyTerms": sum(len(c["keyTerms"]) for c in ALL_CHAPTERS),
            "facts": sum(len(c["facts"]) for c in ALL_CHAPTERS),
            "scenes": sum(len(c["scenePlan"]) for c in ALL_CHAPTERS),
            "quizItems": sum(len(c["quiz"]) for c in ALL_CHAPTERS),
        },
        "themes": themes_out,
    }


README_AR = """# مكتبة المنهاج — U8 Curriculum Library (v2.6)

> **تحويل الكتاب المدرسي إلى عناصر قابلة لإعادة الاستخدام.** كل فصل من
> فصول SVT الرابعة علوم تجريبية (CNP تونس 2010) أصبح ملف JSON جاهزاً
> يغذّي خط إنتاج الفيديو مباشرة: أهداف، أسئلة، مفردات عربية-فرنسية،
> مفاهيم بتجسيد بصري، حقائق موثقة، خطة مشاهد بالأصول الجاهزة، وتمارين
> باك مع التصحيح.

## البنية

```
library/curriculum/
├── programme-4scs.json     ← خريطة البرنامج (5 محاور × 15 فصلاً) والإحصائيات
└── chapters/
    ├── t1-c1-fonction-reproductrice-homme.json
    ├── t1-c2-... (3 فصول المحور الأول)
    ├── t2-c1-brassage... / t2-c2-... (فصلا الوراثة)
    ├── t3-evolution-biologique.json (المحور الثالث فصل وحيد)
    ├── t4-c1 ... t4-c5 (5 فصول الفيزيولوجيا العصبية)
    └── t5-c1 ... t5-c4 (4 فصول المناعة)
```

## الاستعمال من قناة الإنتاج

```bash
# استكشاف البرنامج
python scripts/curriculum.py list
python scripts/curriculum.py info t5-c3-deroulement-reponse-immunitaire

# تصدير فصل إلى مساحة عمل درس (lesson.json جاهزة للمرحلة التالية)
python scripts/curriculum.py export t5-c3-deroulement-reponse-immunitaire --to output/lecon-reponse/

# تغطية الأصول عبر الفصول كلها
python scripts/curriculum.py coverage
```

ملف الفصل يحوي `scenePlan` حيث كل مشهد يشير بمعرّفات إلى أصول مخزن U7
(`assets.recommended`) — نفس المعرّفات في `library/INDEX.json`، فلا حاجة
لبناء أي شيء من الصفر عند إنتاج أي فيديو من فيديوهات الكتاب الـ15.

## المخاطرة العلمية

- كل ملف يحمل `facts` موثقة المصدر (الكتاب المدرسي CNP 2010) مع درجة ثقة.
- الأصول المرجعية مستندها مزدوج: الكتاب المدرسي (ملاحظات manifest) + فصول
  OpenStax مُتحقَّق من روابطها (في `sources`).
- الفصول بانتظار بوابة المراجعة العلمية كأصول U7 (status: review).

## العلاقة مع الوحدات الأخرى

| الوحدة | العلاقة |
|---|---|
| U1 (مكتبة 3D) | scenePlan يستدعي بنّائها عبر أصول U7 |
| U7 (مخزن الأصول) | `assets.recommended` = معرّفات asset.json |
| U3/U4 (صوت ومشاهد) | ملف الفصل يُصدَّر كـ lesson.json فيبدأ خط الإنتاج |
| قالب lesson-brief | الحقول نفسها تملأ تلقائياً بدل يدوياً |
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.dry_run:
        for c in ALL_CHAPTERS:
            print(f"[dry] chapters/{c['id']}.json — {c['title']['fr']}")
        return

    # 1) schéma
    schema_path = ROOT / "library" / "schemas" / "chapter.schema.json"
    schema_path.write_text(json.dumps(CHAPTER_SCHEMA, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
    print(f"  ✓ schemas/chapter.schema.json")

    # 2) fichiers chapitres
    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    for c in ALL_CHAPTERS:
        out = dict(c)
        out["$schema"] = "../../schemas/chapter.schema.json"
        # réordonner: $schema d'abord
        out = {"$schema": out.pop("$schema"), **out}
        p = CHAPTERS_DIR / f"{c['id']}.json"
        p.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"  ✓ chapters/{c['id']}.json")

    # 3) programme + README
    (CUR / "programme-4scs.json").write_text(
        json.dumps(build_programme(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("  ✓ programme-4scs.json")
    (CUR / "README.md").write_text(README_AR, encoding="utf-8")
    print("  ✓ README.md")

    n = len(ALL_CHAPTERS)
    stats = build_programme()["counts"]
    print(f"[eduai v2.6] {n} chapitres · {stats['keyTerms']} مفردة · "
          f"{stats['facts']} حقيقة · {stats['scenes']} مشهداً · {stats['quizItems']} سؤالاً")


if __name__ == "__main__":
    main()
