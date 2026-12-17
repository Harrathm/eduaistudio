#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio — أداة التحقق الإجبارية
==========================================
تتحقق من lesson.json / storyboard.json / scene.json ضد المخططات والقواعد الدلالية.
يستخدمها الوكيل بعد كل ناتج، وتُستدعى يدوياً:

    python scripts/validate.py output/<slug>/storyboard.json
    python scripts/validate.py --all          (كل الدروس في output/ وexamples/)

رمز الخروج: 0 = ناجح كلياً — 1 = يوجد فشل واحد على الأقل.
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(ROOT, "config", "video.properties.json")
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
from lang_utils import resolve_lang, lang_preset  # noqa: E402  (v2.3)

# ---------------------------------------------------------------- أدوات عامة

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_config():
    if os.path.exists(CONFIG_PATH):
        return load_json(CONFIG_PATH)
    return None

class Report:
    def __init__(self, name):
        self.name = name
        self.fails = []
        self.warns = []
        self.infos = []

    def fail(self, where, msg):
        self.fails.append(f"[{where}] {msg}")

    def warn(self, where, msg):
        self.warns.append(f"[{where}] {msg}")

    def info(self, where, msg):
        self.infos.append(f"[{where}] {msg}")

    @property
    def ok(self):
        return not self.fails

# ---------------------------------------------------- مدقق مصغر بديل للمكتبة

TYPE_MAP = {
    "object": dict, "array": list, "string": str,
    "number": (int, float), "integer": int,
    "boolean": bool, "null": type(None),
}

def mini_validate(data, schema, path, rep):
    """مدقق فرعي يدعم: type/required/properties/items/enum/pattern/
    minItems/minLength/minimum/maximum/const — يكفي لمخططاتنا."""
    if "const" in schema and data != schema["const"]:
        rep.fail(path, f"القيمة يجب أن تكون ثابتة: {schema['const']!r}")
        return
    if "enum" in schema and data not in schema["enum"]:
        rep.fail(path, f"القيمة {data!r} ليست ضمن: {schema['enum']}")
        return
    stypes = schema.get("type")
    if stypes:
        if not isinstance(stypes, list):
            stypes = [stypes]
        py_types = tuple(TYPE_MAP[t] for t in stypes if t in TYPE_MAP)
        if py_types and not isinstance(data, py_types):
            rep.fail(path, f"النوع مطلوب {stypes} لكن وجد {type(data).__name__}")
            return
        if ("integer" in stypes or "number" in stypes) and isinstance(data, bool):
            rep.fail(path, "قيمة منطقية في موضع رقمي")
            return
    if isinstance(data, str):
        if "minLength" in schema and len(data) < schema["minLength"]:
            rep.fail(path, f"طول أقل من {schema['minLength']}")
        if "pattern" in schema and not re.search(schema["pattern"], data):
            rep.fail(path, f"لا يطابق النمط {schema['pattern']}")
    if isinstance(data, (int, float)) and not isinstance(data, bool):
        if "minimum" in schema and data < schema["minimum"]:
            rep.fail(path, f"أقل من الحد الأدنى {schema['minimum']}")
        if "maximum" in schema and data > schema["maximum"]:
            rep.fail(path, f"أعلى من الحد الأقصى {schema['maximum']}")
        if "exclusiveMinimum" in schema and data <= schema["exclusiveMinimum"]:
            rep.fail(path, f"يجب أن يتجاوز {schema['exclusiveMinimum']}")
    if isinstance(data, dict):
        for req in schema.get("required", []):
            if req not in data:
                rep.fail(path, f"حقل إلزامي مفقود: {req}")
        for key, sub in schema.get("properties", {}).items():
            if key in data:
                mini_validate(data[key], sub, f"{path}.{key}", rep)
    if isinstance(data, list):
        if "minItems" in schema and len(data) < schema["minItems"]:
            rep.fail(path, f"عدد العناصر أقل من {schema['minItems']}")
        if "items" in schema:
            for i, item in enumerate(data):
                mini_validate(item, schema["items"], f"{path}[{i}]", rep)

def schema_validate(data, schema, rep):
    """يحاول jsonschema الرسمية أولاً ثم يرجع للمدقق المصغر."""
    try:
        import jsonschema  # type: ignore
        try:
            jsonschema.validate(data, schema)
        except jsonschema.ValidationError as e:
            loc = "$" + ".".join(str(p) for p in e.absolute_path)
            rep.fail(loc, e.message)
    except ImportError:
        mini_validate(data, schema, "$", rep)

# ------------------------------------------------- قواعد دلالية: lesson

def check_lesson(data, path, rep, config, strict_v3=False):
    # مطابقة slug مع اسم المجلد
    parent = os.path.basename(os.path.dirname(os.path.abspath(path)))
    if data.get("slug") and data["slug"] != parent:
        rep.fail("slug", f"الـ slug ({data['slug']}) لا يطابق اسم المجلد ({parent})")
    low = [f for f in data.get("facts", []) if f.get("confidence") == "low"]
    if low:
        rep.warn("facts", f"{len(low)} معلومة بثقة منخفضة تحتاج رأي المستخدم: "
                          + "، ".join(f.get("id", "؟") for f in low))
    # v2.3: كل حقيقة تحتاج صياغة — بلغة الدرس إن حُددت، وإلا العربية
    lang = data.get("language") if data.get("language") in ("ar", "fr", "en") else "ar"
    stmt_field = {"ar": "statementAr", "fr": "statementFr", "en": "statementEn"}[lang]
    for f in data.get("facts", []):
        if not (f.get("statementAr") or f.get("statementFr") or f.get("statementEn")):
            rep.fail("facts", f"الحقيقة {f.get('id', '؟')} بلا أي صياغة "
                             "(statementAr/Fr/En)")
        elif not f.get(stmt_field):
            rep.warn("facts", f"الحقيقة {f.get('id', '؟')} بلا {stmt_field} "
                              "مطابقة للغة الدرس")

# --------------------------------------------- قواعد دلالية: storyboard

def _format_def(data, config):
    """v3.1.0: تعريف صيغة الستوري بورد — غياب الحقل = lesson-full (توافق تاريخي)."""
    fmt = data.get("format") or "lesson-full"
    fmts = (config or {}).get("storyboardFormats", {})
    return fmt, fmts.get(fmt)

def check_storyboard(data, path, rep, config, strict_v3=False):
    scenes = data.get("scenes", [])
    # v2.3: لغة الدرس — كل فحوص النص تتبعها
    lang = resolve_lang(data, config)
    preset = lang_preset(lang, config)
    # v3.1.0: صيغة الستوري بورد تحدد المدد والميزانيات
    fmt, fmt_def = _format_def(data, config)
    brand_std = fmt == "brand-standard" and fmt_def is not None
    # 1) تسلسل المعرفات بلا فجوات
    expected = [f"S{i:02d}" for i in range(1, len(scenes) + 1)]
    actual = [s.get("id") for s in scenes]
    if actual != expected:
        rep.fail("ids", f"المعرفات يجب أن تكون متسلسلة {expected[:3]}... وجدنا: {actual}")
    # 2) سلسلة الزمن متصلة
    t = 0.0
    for s in scenes:
        if abs(s.get("start", -1) - t) > 0.05:
            rep.fail(s.get("id", "؟"), f"بداية المشهد {s.get('start')} لكن المتوقع {round(t, 2)}")
        t = round(t + s.get("duration", 0), 2)
    # 3) المدة الكلية
    if abs(data.get("totalDuration", -1) - t) > 0.05:
        rep.fail("totalDuration", f"المجموع المعلن {data.get('totalDuration')} لكن الفعلي {round(t, 2)}")
    # 4) حدود المدد من ملف الخصائص — v3.1.0: لكل صيغة حدودها
    if config:
        if brand_std:
            smin = fmt_def["scene"]["min"]
            smax = fmt_def["scene"]["max"]
            drange = fmt_def["totalDuration"]
            dmin, dmax = drange["min"], drange["max"]
            # ميزانية الكلمات لكل لغة من تعريف الصيغة مباشرة
            wb = fmt_def.get("voiceoverWords", {}).get(lang) or {"min": 0, "max": 10**9}
            wmin, wmax = wb["min"], wb["max"]
        else:
            smin = config["structure"]["scene"]["min"]
            smax = config["structure"]["scene"]["max"]
            dmin = config["video"]["standardDuration"]["min"]
            dmax = config["video"]["standardDuration"]["max"]
            # v2.3: الميزانية معايرة للعربية 130wpm — تتمدد بنسبة معدل اللغة
            wmin = config["quality"]["voiceoverTotalWords"]["min"]
            wmax = config["quality"]["voiceoverTotalWords"]["max"]
            scale = preset["wpm"] / 130.0
            wmin, wmax = round(wmin * scale), round(wmax * scale)
        for s in scenes:
            d = s.get("duration", 0)
            # v3.1.0: الجينيريك في brand-standard يُعفى من حد الصف الأدنى (≤ 3 ث)
            intro_exempt = brand_std and s.get("type") == "intro"
            lo = 0.5 if intro_exempt else smin
            if not (lo <= d <= smax):
                rep.fail(s["id"], f"المدة {d} خارج النطاق [{lo}, {smax}]")
        if not (dmin <= t <= dmax):
            rep.fail("duration", f"مدة الفيديو {round(t)} ث خارج نطاق صيغة {fmt} [{dmin}, {dmax}]")
        wtotal = data.get("voiceoverWordsTotal", -1)
        wsum = sum(s.get("voiceover", {}).get("words", 0) for s in scenes)
        if wtotal != wsum:
            rep.fail("voiceoverWordsTotal", f"المعلن {wtotal} لكن مجموع المشاهد {wsum}")
        if not (wmin <= wsum <= wmax):
            rep.fail("words", f"مجموع كلمات التعليق {wsum} خارج نطاق صيغة {fmt} [{wmin}, {wmax}]")
        # v3.1.0 — storyboard type: قواعد الصيغة القياسية للعلامة
        if brand_std:
            motion = config.get("motion", {})
            gmax = motion.get("genericMaxSeconds", 3)
            for s in scenes:
                if s.get("type") == "intro" and s.get("duration", 0) > gmax:
                    rep.fail(s["id"], f"الجينيريك {s.get('duration')} ث > {gmax} ث (الحد الأقصى للجينيريك)")
            # اللوحة 2 (hook) إلزامية
            if "hook" not in types_scenes(scenes):
                rep.fail("structure", "لا توجد لوحة hook (الاختص الثانية 3-20 ث) — إلزامية في brand-standard")
            # أرقام اللوحات تتصاعد وتحترم نوافذها الزمنية
            plans_def = {p["plan"]: p for p in fmt_def.get("plans", [])}
            last_plan = 0
            for s in scenes:
                pno = s.get("plan")
                if pno is None:
                    continue
                if pno < last_plan:
                    rep.fail(s["id"], f"رقم اللوحة {pno} يتراجع (السابق {last_plan}) — تتقدم فقط")
                last_plan = max(last_plan, pno)
                pdef = plans_def.get(pno)
                if pdef:
                    w = pdef.get("window")
                    if w:
                        send = s.get("start", 0) + s.get("duration", 0)
                        if s.get("start", 0) < w["start"] - 1 or send > w["end"] + 1:
                            rep.warn(s["id"], f"اللوحة {pno} تتجاوز نافذتها [{w['start']}, {w['end']}] ث (المشهد {s.get('start')}→{round(send, 1)})")
    # 5) سرعة السرد الضمنية لكل مشهد (تحذير فقط)
    for s in scenes:
        d = s.get("duration", 0)
        w = s.get("voiceover", {}).get("words", 0)
        if d > 1.5 and w > 0:
            wpm = w * 60 / (d - 1.5)
            if not (85 <= wpm <= 175):
                rep.warn(s["id"], f"سرعة سرد ضمنية {round(wpm)} كلمة/دقيقة (النطاق المريح 85-175)")
    # 6) قواعد المحركات
    blenders = [s["id"] for s in scenes if s.get("engine") == "blender"]
    if len(blenders) > 1:
        rep.fail("engines", f"مشاهد Blender متعددة ({blenders}) — المسموح مشهد واحد")
    types = [s.get("type") for s in scenes]
    if "intro" not in types:
        rep.warn("structure", "لا يوجد مشهد intro افتتاحي")
    if "outro" not in types:
        rep.warn("structure", "لا يوجد مشهد outro ختامي")
    quizzes = types.count("quiz")
    if quizzes > 2:
        rep.warn("structure", f"{quizzes} مشاهد quiz — كثيرة لدرس واحد")
    if brand_std and quizzes > 0:
        rep.warn("structure", f"{quizzes} مشهد quiz في صيغة brand-standard — التقييم يذهب إلى التمرين المرافق")
    # 7) وجود أسرة نصية فارغة — بمفتاح لغة الدرس (v2.3)
    for s in scenes:
        if not s.get("onScreenText", {}).get(lang, "").strip():
            rep.fail(s["id"], f"onScreenText.{lang} فارغ — كل مشهد يحتاج نصاً "
                             f"على الشاشة بلغة الدرس ({lang})")
        vo = (s.get("voiceover") or {}).get(lang, "").strip()
        if len(vo) < 10:
            rep.fail(s["id"], f"voiceover.{lang} أقصر من 10 محارف — التعليق "
                             "إلزامي بلغة الدرس")

    # 8) قواعد de continuité (EDUAI Continuity Engine — partie intégrante de validate.py)
    check_storyboard_continuity(data, path, rep, config)
    # 9) Contrôles continuité V3 (optionnels, activés uniquement si champs présents)
    check_storyboard_continuity_v3(data, path, rep, config, strict_v3)

def check_storyboard_continuity(data, path, rep, config, strict_v3=False):
    """
    Vérifie la continuité inter-scènes du storyboard :
    - traçabilité des faits (factsUsed ⊂ lesson.json → facts)
    - cohérence du contexte (incoming_context si prerequisites)
    - justification des transitions (pas de fade/fade systématique sans justification)
    """
    sdir = os.path.dirname(os.path.abspath(path))
    scenes = data.get("scenes", [])
    lesson_path = os.path.join(sdir, "lesson.json")
    lesson = None
    if os.path.exists(lesson_path):
        try:
            lesson = load_json(lesson_path)
        except Exception:
            lesson = None
    valid_fact_ids = set()
    if lesson:
        valid_fact_ids = {f.get("id") for f in lesson.get("facts", []) if f.get("id")}

    scene_ids = {s.get("id") for s in scenes}
    for s in scenes:
        sid = s.get("id", "؟")

        # 8a) Traçabilité scientifique : chaque fait utilisé doit exister dans lesson.json
        for fid in s.get("factsUsed", []):
            if fid and valid_fact_ids and fid not in valid_fact_ids:
                rep.fail(sid, f"fait '{fid}' utilisé mais absent de lesson.json → facts "
                             f"(traçabilité scientifique rompue)")

        # 8b) Cohérence du contexte : incoming_context requis si des prerequisites existent
        prereqs = s.get("prerequisites", [])
        incoming = s.get("incoming_context", "")
        if prereqs and not (incoming or "").strip():
            rep.warn(sid, f"scène avec prerequisites {prereqs} mais incoming_context vide — "
                         f"le contexte des scènes précédentes n'est pas transmis")
        if not prereqs and (incoming or "").strip():
            rep.warn(sid, f"scène sans prerequisites mais incoming_context renseigné — "
                         f"incohérent (première scène ou scène autonome)")

        # 8c) Validation des prerequisites : doivent exister et être antérieurs
        try:
            sid_num = int(sid[1:]) if sid.startswith("S") else 0
        except ValueError:
            sid_num = 0
        for p in prereqs:
            if p not in scene_ids:
                rep.fail(sid, f"prerequisite '{p}' inconnu (n'existe pas dans le storyboard)")
            else:
                try:
                    p_num = int(p[1:]) if p.startswith("S") else 0
                except ValueError:
                    p_num = 0
                if p_num >= sid_num:
                    rep.fail(sid, f"prerequisite '{p}' n'est pas antérieur à {sid} — "
                                 f"cycles interdits dans le graphe de dépendances")

        # 8d) Justification des transitions : warning sur fade/fade sans justification pour les scènes non intro/outro
        stype = s.get("type")
        trans = s.get("transitions", {}) or {}
        tin = trans.get("in", "fade")
        tout = trans.get("out", "fade")
        tin_j = trans.get("in_justification", "")
        tout_j = trans.get("out_justification", "")
        if tin == "fade" and tout == "fade" and stype not in ("intro", "outro"):
            if not tin_j.strip() or not tout_j.strip():
                rep.warn(sid, f"transition fade/fade sans justification narrative — "
                             f"préciser transitions.in_justification et transitions.out_justification")

def _detect_cycle(scenes):
    """Détecte un cycle dans le graphe dependsOn (DFS). Retourne True si cycle."""
    adj = {}
    for s in scenes:
        sid = s.get("id")
        prereqs = (s.get("prerequisites", []) or []) + (s.get("dependsOn", []) or [])
        adj[sid] = [p for p in prereqs if p]
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {sid: WHITE for sid in adj}

    def dfs(u):
        color[u] = GRAY
        for v in adj.get(u, []):
            if v not in color:
                continue
            if color[v] == GRAY:
                return True
            if color[v] == WHITE and dfs(v):
                return True
        color[u] = BLACK
        return False

    for sid in adj:
        if color[sid] == WHITE and dfs(sid):
            return True
    return False


def _has_v3_fields(scenes):
    """Retourne True si au moins une scène contient un champ V3 spécifique
    (narrativeRole, visualRefs, addressesMisconceptions, learningObjective,
    concepts, dependsOn, continuity_constraints). Un champ présent mais vide
    est considéré comme présent (le contrôle signalera le vide)."""
    v3_fields = ("narrativeRole", "visualRefs", "addressesMisconceptions",
                 "learningObjective", "concepts", "dependsOn",
                 "continuity_constraints")
    for s in scenes:
        for f in v3_fields:
            if f in s:
                return True
    return False


def _has_narrative_fields(scenes):
    """Retourne True si au moins une scène contient un champ narratif V3
    (narrativeRole, transitions.prepares_next_scene, incoming_context)."""
    for s in scenes:
        if "narrativeRole" in s:
            return True
        tr = s.get("transitions", {}) or {}
        if "prepares_next_scene" in tr:
            return True
        if "incoming_context" in s:
            return True
    return False


def _has_transition_justification(scenes):
    """Retourne True si au moins une scène contient une justification de
    transition V3 (in_justification / out_justification)."""
    for s in scenes:
        tr = s.get("transitions", {}) or {}
        if "in_justification" in tr or "out_justification" in tr:
            return True
    return False


def _get_theme_color_tokens(theme):
    """Extrait tous les tokens de couleur d'eduai.theme.json (nested dict)."""
    tokens = set()
    colors = theme.get("colors", {}) or {}
    def walk(obj, prefix=""):
        if isinstance(obj, dict):
            for k, v in obj.items():
                key = f"{prefix}.{k}" if prefix else k
                if isinstance(v, str) and v.startswith("#"):
                    tokens.add(key)
                elif isinstance(v, dict):
                    walk(v, key)
    walk(colors)
    return tokens


def _forbidden_motif_found(text):
    """Détecte un motif interdit de la charte v3.8 anti-slop dans un texte."""
    if not text:
        return None
    text_l = text.lower()
    for motif in ["glow", "pulsation", "halo", "vert hors palette", "vert_hors_palette",
                  "dégradé décoratif", "degrade_decoratif", "ombre lumineuse", "vignette"]:
        if motif in text_l:
            return motif
    return None


def check_storyboard_continuity_v3(data, path, rep, config, strict_v3=False):
    """
    Contrôles continuité V3 (section 5.3 d) du rapport d'audit).
    Tous activés UNIQUEMENT si les champs concernés sont présents (rétrocompatibilité R3).
    Sévérité : ERREUR par défaut pour les contrôles structurels, AVERTISSEMENT pour les
    contrôles de qualité. --strict-v3 promeut les avertissements en erreurs.
    """
    sdir = os.path.dirname(os.path.abspath(path))
    scenes = data.get("scenes", []) or []
    scene_ids = {s.get("id") for s in scenes if s.get("id")}

    # Chargement de lesson.json (nécessaire pour plusieurs contrôles)
    lesson_path = os.path.join(sdir, "lesson.json")
    lesson = None
    if os.path.exists(lesson_path):
        try:
            lesson = load_json(lesson_path)
        except Exception:
            lesson = None

    lang = resolve_lang(data, config) if config else "ar"
    preset = lang_preset(lang, config) if config else {"wpm": 130}
    wpm = preset.get("wpm", 130)

    # Chargement du thème eduai.theme.json pour contrôle des couleurs (C2-8)
    theme = None
    theme_path = os.path.join(ROOT, "config", "eduai.theme.json")
    if os.path.exists(theme_path):
        try:
            theme = load_json(theme_path)
        except Exception:
            theme = None
    theme_color_tokens = _get_theme_color_tokens(theme) if theme else set()

    has_v3 = _has_v3_fields(scenes)
    has_narrative = _has_narrative_fields(scenes)
    has_transition_justification = _has_transition_justification(scenes)

    # ---- C2-1 : faitsUsed déjà couvert par check_storyboard_continuity (8a) ----
    # (pas de duplication ici)

    # ---- C2-2 : traçabilité des termes onScreenText -> lesson.keyTerms ----
    # Activé uniquement si onScreenText.terms est renseigné (champ existant)
    lesson_terms = set()
    if lesson:
        for t in lesson.get("keyTerms", []) or []:
            ar = t.get("ar", "")
            if ar:
                lesson_terms.add(ar)
            fr = t.get("fr", "")
            if fr:
                lesson_terms.add(fr)
    any_terms = any((s.get("onScreenText", {}) or {}).get("terms") for s in scenes)
    if lesson_terms and any_terms:
        for s in scenes:
            sid = s.get("id", "؟")
            terms = (s.get("onScreenText", {}) or {}).get("terms", []) or []
            for term in terms:
                if term not in lesson_terms:
                    rep.warn(sid, f"terme '{term}' dans onScreenText.terms non résolu dans "
                                 f"lesson.json → keyTerms (traçabilité terme)")

    # ---- C2-3 : détection de cycle dans le DAG dependsOn ----
    # Activé uniquement si prerequisites/dependsOn est renseigné
    if any((s.get("prerequisites") or s.get("dependsOn")) for s in scenes):
        if _detect_cycle(scenes):
            rep.fail("dag", "cycle détecté dans le graphe de dépendances (dependsOn/prerequisites) — "
                         "le DAG doit être acyclique")

    # ---- C2-4 : miroir des transitions in(Sn) == out(Sn-1) ----
    # Activé uniquement si une justification de transition V3 est présente
    if has_transition_justification:
        for i in range(1, len(scenes)):
            cur = scenes[i]
            prev = scenes[i - 1]
            cur_trans = cur.get("transitions", {}) or {}
            prev_trans = prev.get("transitions", {}) or {}
            cur_in = cur_trans.get("in", "fade")
            prev_out = prev_trans.get("out", "fade")
            if cur_in != prev_out:
                rep.warn(cur.get("id", "؟"), f"miroir de transition non respecté : "
                             f"in={cur_in} (S{i+1:02d}) != out={prev_out} (S{i:02d})")

    # ---- C2-5 : interdiction du fondu par défaut à partir de la 3e scène
    # consécutive du même chapitre ----
    # Activé uniquement si une justification de transition V3 est présente
    if has_transition_justification:
        fade_run = 0
        current_chapter = None
        for s in scenes:
            sid = s.get("id", "؟")
            stype = s.get("type")
            trans = s.get("transitions", {}) or {}
            chapter = s.get("chapter")
            is_fade_fade = trans.get("in", "fade") == "fade" and trans.get("out", "fade") == "fade"
            justified = bool((trans.get("in_justification", "") or "").strip() or
                             (trans.get("out_justification", "") or "").strip())
            if chapter == current_chapter and is_fade_fade:
                fade_run += 1
            else:
                fade_run = 1 if is_fade_fade else 0
                current_chapter = chapter
            if fade_run >= 3 and is_fade_fade and not justified and stype not in ("intro", "outro"):
                rep.warn(sid, f"{fade_run} scènes consécutives en fade/fade sans justification "
                             f"dans le chapitre {chapter} — justification narrative requise")

    # ---- C2-6 : trois réponses narratives (pourquoi maintenant / lien précédent /
    # préparation suivant) ----
    # Activé uniquement si un champ narratif V3 est renseigné
    if has_narrative:
        for s in scenes:
            sid = s.get("id", "؟")
            narrative_role = s.get("narrativeRole", "")
            prepares = (s.get("transitions", {}) or {}).get("prepares_next_scene", "")
            has_narr = bool(narrative_role and narrative_role.strip())
            has_prep = bool(prepares and prepares.strip())
            incoming = s.get("incoming_context", "")
            has_link = bool(incoming and incoming.strip())
            if not (has_narr or has_link):
                rep.warn(sid, f"réponse narrative manquante : 'pourquoi maintenant' / 'lien au précédent' "
                             f"(renseigner narrativeRole ou incoming_context)")
            if not has_prep:
                rep.warn(sid, f"préparation du suivant manquante : renseigner "
                             f"transitions.prepares_next_scene")

    # ---- C2-7 : cohérence durée / mots / respiration (écart > 20 %) ----
    # Activé uniquement si un champ V3 est présent (projet V3 identifié)
    if has_v3:
        for s in scenes:
            sid = s.get("id", "؟")
            dur = s.get("duration", 0)
            words = (s.get("voiceover", {}) or {}).get("words", 0)
            if dur > 1.5 and words > 0:
                duree_formule = words * 60 / wpm
                if duree_formule > 0:
                    ecart = abs(dur - duree_formule) / duree_formule
                    if ecart > 0.20:
                        rep.warn(sid, f"écart durée/mots > 20 % : déclarée {dur}s, "
                                     f"formule {round(duree_formule, 1)}s ({words} mots @ {wpm} wpm)")

    # ---- C2-8 : visualRefs vs bible visuelle, couleurs du thème, interdiction motifs v3.8 ----
    # Activé uniquement si visualRefs est renseigné ou si une bible visuelle existe
    any_vrefs = any(s.get("visualRefs") for s in scenes)
    bible_path = os.path.join(sdir, "visual_continuity_bible.json")
    bible_exists = os.path.exists(bible_path)
    bible_elements = {}
    if bible_exists:
        try:
            bible_data = load_json(bible_path)
            for el in bible_data.get("elements", []) or []:
                if el.get("id"):
                    bible_elements[el["id"]] = el
        except Exception:
            bible_exists = False
            bible_elements = {}

    if any_vrefs or bible_exists:
        # 8a : visualRefs doivent exister dans la bible (si bible présente)
        bible_refs = set(bible_elements.keys())
        if bible_exists:
            for s in scenes:
                sid = s.get("id", "؟")
                for vr in s.get("visualRefs", []) or []:
                    if vr not in bible_refs:
                        rep.warn(sid, f"visualRef '{vr}' absent de visual_continuity_bible.json")

        # 8b : colorToken des éléments de la bible doit être un token du thème
        for el_id, el in bible_elements.items():
            ct = el.get("colorToken", "")
            if ct and theme_color_tokens and ct not in theme_color_tokens:
                rep.warn(el_id, f"colorToken '{ct}' n'est pas un jeton de couleur du thème "
                             f"eduai.theme.json (hex libre interdit)")
            # 8c : formStyle ne doit pas contenir de motif interdit
            motif = _forbidden_motif_found(el.get("formStyle", ""))
            if motif:
                rep.warn(el_id, f"motif interdit '{motif}' détecté dans formStyle (charte v3.8 anti-slop)")
            # 8d : continuityConstraint ne doit pas contenir de motif interdit
            motif2 = _forbidden_motif_found(el.get("continuityConstraint", ""))
            if motif2:
                rep.warn(el_id, f"motif interdit '{motif2}' détecté dans continuityConstraint (charte v3.8 anti-slop)")

        # 8e : visualRefConventions du digest (si présentes) — couleur doit être un token du thème
        for s in scenes:
            sid = s.get("id", "؟")
            ic = s.get("incoming_context", {}) or {}
            for conv in ic.get("visualRefConventions", []) or []:
                ct = conv.get("colorToken", "")
                if ct and theme_color_tokens and ct not in theme_color_tokens:
                    rep.warn(sid, f"colorToken '{ct}' pour visualRef '{conv.get('id')}' n'est pas "
                             f"un jeton du thème eduai.theme.json")
                motif = _forbidden_motif_found(conv.get("formStyle", ""))
                if motif:
                    rep.warn(sid, f"motif interdit '{motif}' détecté dans formStyle du visualRef "
                             f"'{conv.get('id')}' (charte v3.8 anti-slop)")

        # 8f : détection de collision couleur+forme entre éléments Vxx différents
        # Deux éléments de concepts différents ne doivent pas partager le même
        # couple (colorToken, formStyle). En --strict-v3, c'est une ERREUR.
        seen_signatures = {}
        for el_id, el in bible_elements.items():
            ct = el.get("colorToken", "")
            fs = el.get("formStyle", "")
            signature = (ct, fs)
            if signature in seen_signatures:
                other_id = seen_signatures[signature]
                msg = (f"collision visuelle : '{el_id}' et '{other_id}' partagent le même "
                       f"couleur '{ct}' et forme '{fs[:40]}…' — deux éléments de concepts "
                       f"différents doivent être distinguables")
                if strict_v3:
                    rep.fail(el_id, msg)
                else:
                    rep.warn(el_id, msg)
            else:
                seen_signatures[signature] = el_id

        if not bible_exists:
            rep.info("visualRefs", "visual_continuity_bible.json absente — les visualRefs ne peuvent "
                         "pas être croisées (bible attendue en C4)")

def types_scenes(scenes):
    return [s.get("type") for s in scenes]

# ------------------------------------------------- قواعد دلالية: scene

def check_scene(data, path, rep, config, strict_v3=False):
    sdir = os.path.dirname(os.path.abspath(path))
    # مطابقة المعرف مع المجلد
    dirname = os.path.basename(sdir)
    if data.get("sceneId") and not dirname.startswith(data["sceneId"]):
        rep.fail("dir", f"مجلد المشهد ({dirname}) يجب أن يبدأ بمعرف المشهد ({data['sceneId']})")
    # وجود ملف الدخول
    entry = data.get("entryFile")
    if entry and not os.path.exists(os.path.join(sdir, entry)):
        rep.fail("entryFile", f"الملف غير موجود: {entry}")
    # حقول المحرك
    eng = data.get("engine")
    es = data.get("engineSpecific", {}) or {}
    if eng == "remotion" and not es.get("compositionId"):
        rep.fail("engineSpecific", "مشاهد Remotion تتطلب compositionId")
    if eng == "manim":
        if not es.get("sceneClass"):
            rep.fail("engineSpecific", "مشاهد Manim تتطلب sceneClass")
        entry_path = os.path.join(sdir, entry) if entry else None
        if entry_path and os.path.exists(entry_path):
            src = open(entry_path, encoding="utf-8").read()
            if es.get("sceneClass") and f"class {es['sceneClass']}" not in src:
                rep.fail("sceneClass", f"الكلاس {es['sceneClass']} غير موجود في {entry}")
            if "EduaiScene" not in src:
                rep.warn("style", "المشهد لا يرث من EduaiScene (المطلوب في eduai_style.py)")
    if eng == "blender":
        script = es.get("scriptFile")
        if not script:
            rep.fail("engineSpecific", "مشاهد Blender تتطلب scriptFile")
        elif not os.path.exists(os.path.join(sdir, script)):
            rep.fail("scriptFile", f"السكريبت غير موجود: {script}")
    # اتساق المدة مع الإطارات
    d, fr = data.get("durationSeconds"), data.get("durationFrames")
    if config and d and fr:
        fps = config["video"]["fps"]
        if abs(fr - round(d * fps)) > 1:
            rep.warn("frames", f"durationFrames={fr} لا يطابق {d}ث × {fps}fps = {round(d * fps)}")

# ------------------------------------------------- قواعد دلالية: voice (v2)

def check_voice(data, path, rep, config, strict_v3=False):
    # المعرفات يجب أن تطابق مشاهد الستوري بورد المجاور
    sb_path = os.path.join(os.path.dirname(os.path.dirname(path)), "storyboard.json")
    if os.path.exists(sb_path):
        sb = load_json(sb_path)
        sb_ids = {s["id"] for s in sb.get("scenes", [])}
        v_ids = [e.get("sceneId") for e in data.get("scenes", [])]
        missing = sb_ids - set(v_ids)
        if missing:
            rep.warn("scenes", f"مشاهد بلا صوت: {', '.join(sorted(missing))}")
        extra = set(v_ids) - sb_ids
        if extra:
            rep.fail("scenes", f"معرفات غير موجودة في الستوري بورد: {', '.join(sorted(extra))}")
        # توقيتات الكلمات متصاعدة وصحيحة
        for e in data.get("scenes", []):
            words = e.get("words", [])
            for i, w in enumerate(words):
                if w.get("end", 0) < w.get("start", 0):
                    rep.fail(e["sceneId"], f"الكلمة {i}: النهاية قبل البداية")
                    break
                if i > 0 and w.get("start", 0) < words[i - 1].get("start", 0):
                    rep.fail(e["sceneId"], f"الكلمة {i}: زمن غير متصاعد")
                    break
            d = e.get("durationSeconds")
            if d and words and words[-1]["end"] > d + 0.5:
                rep.warn(e["sceneId"], f"آخر كلمة تنتهي عند {words[-1]['end']} بعد مدة المقطع {d}")


def check_reference(data, path, rep, config, strict_v3=False):
    # v3.9 — المرجع الأكاديمي المرفق بالفيديو (U10)
    parent = os.path.basename(os.path.dirname(os.path.abspath(path)))
    if data.get("slug") and data["slug"] != parent:
        rep.fail("slug", f"الـ slug ({data['slug']}) لا يطابق اسم مجلد الدرس ({parent})")
    lang = data.get("language") if data.get("language") in ("ar", "fr", "en") else "ar"
    import re as _re
    has_ar = _re.search(r"[\u0600-\u06FF]", data.get("summary", {}).get(lang, "") or "")
    if lang == "ar" and not has_ar:
        rep.warn("summary", "مرجع عربي بلا ملخص عربي — املأ summary.ar")
    for i, f in enumerate(data.get("keyFacts", [])):
        if not f.get("source") or len(f.get("source", "")) < 5:
            rep.fail("keyFacts", f"الحقيقة {i+1} بلا مصدر كاف — لا حقيقة بلا مصدر في المرجع")
    if data.get("status") == "reviewed":
        rv = data.get("review", {})
        if not rv.get("reviewer") or not rv.get("date"):
            rep.fail("status", "reviewed يستلزم review.reviewer + review.date")


# ------------------------------------------------- قواعد دلالية: curriculum (v3.9)

def check_curriculum(data, path, rep, config, strict_v3=False):
    sdir = os.path.dirname(os.path.abspath(path))
    # Vérifier que les concepts Cxx et prérequis Pxx référencés existent
    lesson_path = os.path.join(sdir, "lesson.json")
    lesson = None
    if os.path.exists(lesson_path):
        try:
            lesson = load_json(lesson_path)
        except Exception:
            lesson = None
    lesson_concept_names = set()
    if lesson:
        for c in lesson.get("concepts", []) or []:
            if c.get("name"):
                lesson_concept_names.add(c["name"])
    for comp in data.get("competences", []) or []:
        for cname in comp.get("relatedConcepts", []) or []:
            if lesson_concept_names and cname not in lesson_concept_names:
                rep.warn(comp.get("id", "؟"), f"concept '{cname}' lié à la compétence mais absent de lesson.json → concepts")
    # Vérifier que les préprerquis ont une source
    for p in data.get("prerequisites", []) or []:
        if not p.get("source") or len(p.get("source", "")) < 3:
            rep.warn(p.get("id", "؟"), f"prerequis '{p.get('id')}' sans source identifiable")


# ------------------------------------------------- قواعد دلالية: pedagogical (v3.9)

def check_pedagogical(data, path, rep, config, strict_v3=False):
    sdir = os.path.dirname(os.path.abspath(path))
    lesson_path = os.path.join(sdir, "lesson.json")
    lesson = None
    if os.path.exists(lesson_path):
        try:
            lesson = load_json(lesson_path)
        except Exception:
            lesson = None
    lesson_misconceptions = set()
    if lesson:
        for m in lesson.get("misconceptions", []) or []:
            if m.get("wrong"):
                lesson_misconceptions.add(m["wrong"])
    # Chaque misconception traitée doit correspondre à une misconception de lesson.json
    for m in data.get("misconceptionsTraitees", []) or []:
        wrong = m.get("wrong", "")
        if lesson_misconceptions and wrong not in lesson_misconceptions:
            rep.warn("misconceptions", f"conception erronée '{wrong[:40]}…' traitée mais absente de lesson.json → misconceptions")
        if not m.get("correct") or len(m.get("correct", "")) < 5:
            rep.fail(m.get("wrong", "؟")[:20], f"conception erronée sans correction suffisante (correct ≥ 5 car.)")
        if not m.get("source") or len(m.get("source", "")) < 3:
            rep.fail(m.get("wrong", "؟")[:20], f"conception erronée sans source (manuel / programme / académique)")
    # Vérifier que les scènes liées existent dans le storyboard
    sb_path = os.path.join(sdir, "storyboard.json")
    sb_scene_ids = set()
    if os.path.exists(sb_path):
        try:
            sb = load_json(sb_path)
            sb_scene_ids = {s.get("id") for s in sb.get("scenes", []) if s.get("id")}
        except Exception:
            pass
    for section in ("situationsPedagogiques", "progression"):
        for item in data.get(section, []) or []:
            for sid in item.get("sceneLinks", []) or []:
                if sb_scene_ids and sid not in sb_scene_ids:
                    rep.fail(section, f"scène '{sid}' liée dans {section} mais absente du storyboard")


# ------------------------------------------------- قواعد دلالية: narrative (v3.9)

def check_narrative(data, path, rep, config, strict_v3=False):
    sdir = os.path.dirname(os.path.abspath(path))
    lesson_path = os.path.join(sdir, "lesson.json")
    lesson = None
    if os.path.exists(lesson_path):
        try:
            lesson = load_json(lesson_path)
        except Exception:
            lesson = None
    lesson_fact_ids = set()
    lesson_concept_names = set()
    lesson_misconceptions = set()
    if lesson:
        for f in lesson.get("facts", []) or []:
            if f.get("id"):
                lesson_fact_ids.add(f["id"])
        for c in lesson.get("concepts", []) or []:
            if c.get("name"):
                lesson_concept_names.add(c["name"])
        for m in lesson.get("misconceptions", []) or []:
            if m.get("wrong"):
                lesson_misconceptions.add(m["wrong"])
    sb_path = os.path.join(sdir, "storyboard.json")
    sb_scene_ids = set()
    if os.path.exists(sb_path):
        try:
            sb = load_json(sb_path)
            sb_scene_ids = {s.get("id") for s in sb.get("scenes", []) if s.get("id")}
        except Exception:
            pass
    for seq in data.get("sequences", []) or []:
        sid = seq.get("sceneId", "؟")
        if sb_scene_ids and sid not in sb_scene_ids:
            rep.fail("sequences", f"scène '{sid}' dans narrative_architecture mais absente du storyboard")
        for fname in seq.get("factsUsed", []) or []:
            if lesson_fact_ids and fname not in lesson_fact_ids:
                rep.fail(sid, f"fait '{fname}' utilisé dans la narration mais absent de lesson.json → facts")
        for cname in seq.get("concepts", []) or []:
            if lesson_concept_names and cname not in lesson_concept_names:
                rep.warn(sid, f"concept '{cname}' utilisé dans la narration mais absent de lesson.json → concepts")
        for mname in seq.get("misconceptionsAddressed", []) or []:
            if lesson_misconceptions and mname not in lesson_misconceptions:
                rep.warn(sid, f"conception erronée '{mname[:40]}…' abordée mais absente de lesson.json → misconceptions")
    # Vérifier les contrats de transition
    for ct in data.get("contratsTransition", []) or []:
        if sb_scene_ids:
            if ct.get("from") not in sb_scene_ids:
                rep.fail("contratsTransition", f"scène from '{ct.get('from')}' absente du storyboard")
            if ct.get("to") not in sb_scene_ids:
                rep.fail("contratsTransition", f"scène to '{ct.get('to')}' absente du storyboard")


# --------------------------------------------- قواعد دلالية: mastering (v2)

def check_mastering(data, path, rep, config, strict_v3=False):
    # كل مخرج معلن يجب أن يوجد فعلاً
    lesson_dir = os.path.dirname(os.path.dirname(path))
    for out in data.get("outputs", []):
        f = out.get("file", "")
        if f and not os.path.exists(os.path.join(lesson_dir, f)):
            rep.fail("outputs", f"الملف المعلن غير موجود: {f}")
    if data.get("status") == "mastered" and not data.get("outputs"):
        rep.fail("status", "لا يمكن أن يكون الإتقان mastered بلا مخرجات")


# ----------------------------------------- قواعد دلالية: social-export (v2)

def check_social(data, path, rep, config, strict_v3=False):
    lesson_dir = os.path.dirname(os.path.dirname(path))
    exports = data.get("exports", {})
    if data.get("status") == "exported":
        for plat, rel in exports.items():
            if not os.path.exists(os.path.join(lesson_dir, rel)):
                rep.fail("exports", f"ملف {plat} غير موجود: {rel}")
    thumbs = data.get("thumbnails", "")
    if thumbs and thumbs.startswith("social/thumbnails") and not os.path.exists(
            os.path.join(lesson_dir, thumbs)):
        rep.warn("thumbnails", "مجلد المصغرات المعلن غير موجود")


# ------------------------------------------------- قواعد دلالية: quality_report (v3.9)

def check_quality_report(data, path, rep, config, strict_v3=False):
    # Vérifier que le veto est respecté : si veto.applied=true, statut doit être rejected
    veto = data.get("veto", {}) or {}
    if veto.get("applied") and data.get("status") != "rejected":
        rep.fail("veto", "veto.applied=true mais le statut n'est pas 'rejected' — la règle de veto est impérative")
    if veto.get("applied") and data.get("finalDecision") != "rejected":
        rep.fail("veto", "veto.applied=true mais finalDecision n'est pas 'rejected'")

    # Vérifier que le score ne dépasse pas 100
    score = data.get("overallScore")
    if score is not None and (score < 0 or score > 100):
        rep.fail("overallScore", f"Le score {score} est hors de la plage [0, 100]")

    # Vérifier que le statut est cohérent avec le score (sauf si veto)
    if not veto.get("applied"):
        if score is not None:
            if score >= 90 and data.get("status") not in ("validated",):
                rep.warn("status", f"Score {score} >= 90 mais le statut n'est pas 'validated'")
            elif 80 <= score < 90 and data.get("status") not in ("conditional",):
                rep.warn("status", f"Score {score} dans [80, 89) mais le statut n'est pas 'conditional'")
            elif score < 80 and data.get("status") not in ("revision_required",):
                rep.warn("status", f"Score {score} < 80 mais le statut n'est pas 'revision_required'")

    # Vérifier que le champ notAutomaticProof est présent et vrai
    if data.get("notAutomaticProof") is not True:
        rep.warn("notAutomaticProof", "Le champ notAutomaticProof doit être true (le score n'est jamais une preuve automatique)")

    # Vérifier que les 3 passes sont présentes
    passes = data.get("passes", []) or []
    pass_numbers = [p.get("passNumber") for p in passes if isinstance(p, dict)]
    for required_pass in [1, 2, 3]:
        if required_pass not in pass_numbers:
            rep.warn("passes", f"La passe {required_pass} est manquante dans le registre")

    # Vérifier que les corrections de haute gravité ont reReviewRequired=true
    for p in passes:
        corrections = p.get("correctionsRegister", []) or []
        for c in corrections:
            if not isinstance(c, dict):
                continue
            if c.get("severity") == "high" and not c.get("reReviewRequired"):
                rep.fail("correctionsRegister", f"Correction {c.get('id')} de gravité haute sans reReviewRequired=true")

    # Vérifier que chaque critère a une source valide
    criteria = data.get("criteria", {}) or {}
    valid_sources = {"code", "reviewer", "mixed"}
    for crit_name, crit_data in criteria.items():
        if isinstance(crit_data, dict):
            source = crit_data.get("source")
            if source and source not in valid_sources:
                rep.fail("criteria", f"Critère {crit_name} a une source invalide '{source}' (doit être code/reviewer/mixed)")


# ------------------------------------------------- قواعد دلالية: qa_register (v3.9)

def check_qa_register(data, path, rep, config, strict_v3=False):
    corrections = data.get("corrections", []) or []
    # Vérifier que les IDs sont uniques
    ids = [c.get("id") for c in corrections if isinstance(c, dict)]
    if len(ids) != len(set(ids)):
        rep.fail("corrections", "Des IDs de correction sont dupliqués dans le registre")

    # Vérifier que chaque correction a un passNumber valide
    for c in corrections:
        if not isinstance(c, dict):
            continue
        pn = c.get("passNumber")
        if pn not in [1, 2, 3]:
            rep.fail("corrections", f"Correction {c.get('id')} a un passNumber invalide '{pn}'")

        # Vérifier que si reReviewRequired=true, reReviewedBy est renseigné
        if c.get("reReviewRequired") and not c.get("reReviewedBy"):
            rep.warn("corrections", f"Correction {c.get('id')} a reReviewRequired=true mais pas de reReviewedBy")

        # Une correction de haute gravité doit avoir reReviewRequired=true
        if c.get("severity") == "high" and not c.get("reReviewRequired"):
            rep.fail("correctionsRegister", f"Correction {c.get('id')} de gravité haute sans reReviewRequired=true")

    # Vérifier la cohérence des totaux
    summary = data.get("summary", {}) or {}
    total = len(corrections)
    if summary.get("totalCorrections") is not None and summary.get("totalCorrections") != total:
        rep.warn("qa_register", f"totalCorrections ({summary.get('totalCorrections')}) ne correspond pas au nombre de corrections ({total})")

    open_count = sum(1 for c in corrections if isinstance(c, dict) and c.get("status") == "open")
    if summary.get("totalOpen") is not None and summary.get("totalOpen") != open_count:
        rep.warn("qa_register", f"totalOpen ({summary.get('totalOpen')}) ne correspond pas au nombre de corrections ouvertes ({open_count})")


# ------------------------------------------------------------ المشغل

KIND_BY_SCHEMA = {
    "schemas/lesson.schema.json": ("lesson", "lesson.schema.json", check_lesson),
    "schemas/storyboard.schema.json": ("storyboard", "storyboard.schema.json", check_storyboard),
    "schemas/scene.schema.json": ("scene", "scene.schema.json", check_scene),
    "schemas/voice.schema.json": ("voice", "voice.schema.json", check_voice),
    "schemas/mastering.schema.json": ("mastering", "mastering.schema.json", check_mastering),
    "schemas/social-export.schema.json": ("social", "social-export.schema.json", check_social),
    "schemas/reference.schema.json": ("reference", "reference.schema.json", check_reference),
    "schemas/curriculum.schema.json": ("curriculum", "curriculum.schema.json", check_curriculum),
    "schemas/pedagogical.schema.json": ("pedagogical", "pedagogical.schema.json", check_pedagogical),
    "schemas/narrative.schema.json": ("narrative", "narrative.schema.json", check_narrative),
    "schemas/quality_report.schema.json": ("quality_report", "quality_report.schema.json", check_quality_report),
    "schemas/qa_register.schema.json": ("qa_register", "qa_register.schema.json", check_qa_register),
}

def validate_file(path, config, strict_v3=False):
    rep = Report(path)
    try:
        data = load_json(path)
    except Exception as e:
        rep.fail("json", f"ملف JSON غير صالح: {e}")
        return rep
    kind = data.get("$schema")
    if kind not in KIND_BY_SCHEMA:
        rep.fail("$schema", f"قيمة غير معروفة: {kind!r} — استخدم إحدى: {list(KIND_BY_SCHEMA)}")
        return rep
    _, schema_file, semantic = KIND_BY_SCHEMA[kind]
    schema_path = os.path.join(ROOT, "schemas", schema_file)
    if os.path.exists(schema_path):
        schema_validate(data, load_json(schema_path), rep)
    else:
        rep.warn("schema", f"المخطط غير موجود: {schema_path}")
    try:
        semantic(data, path, rep, config, strict_v3)
    except Exception as e:
        rep.fail("semantic", f"خطأ أثناء الفحص الدلالي: {e}")
    return rep

def discover_all():
    files = []
    names = ("lesson.json", "storyboard.json", "scene.json", "voice.json",
             "social-export.json", "reference.json",
             "quality_assurance_report.json", "qa_register.json")
    for base in ("output", "examples"):
        for dirpath, _dirnames, filenames in os.walk(os.path.join(ROOT, base)):
            for name in names:
                if name in filenames:
                    files.append(os.path.join(dirpath, name))
            # ملفات الإتقان: <slug>_<profile>.json
            for fn in filenames:
                if fn.endswith(".json") and any(
                        fn.endswith(f"_{p}.json") for p in ("standard", "clean", "burned-ar")):
                    files.append(os.path.join(dirpath, fn))
    return files

def main():
    ap = argparse.ArgumentParser(description="أداة التحقق الإجبارية لاستوديو EDUAI")
    ap.add_argument("files", nargs="*", help="ملفات JSON للفحص")
    ap.add_argument("--all", action="store_true", help="افحص كل الدروس في output/ وexamples/")
    ap.add_argument("--strict-v3", action="store_true",
                    help="عزّز التحذيرات V3 إلى أخطاء (بوابة continuité v3.9)")
    args = ap.parse_args()

    files = discover_all() if args.all else args.files
    if not files:
        print("لا ملفات للفحص. الاستعمال: python scripts/validate.py <ملف> | --all [--strict-v3]")
        sys.exit(1)

    config = load_config()
    reports = [validate_file(f, config, strict_v3=args.strict_v3) for f in files]
    total_fails = total_warns = total_infos = 0
    for rep in reports:
        rel = os.path.relpath(rep.name, ROOT)
        # En mode --strict-v3, les avertissements V3 deviennent bloquants
        effective_fails = list(rep.fails)
        effective_warns = list(rep.warns)
        if args.strict_v3:
            effective_fails.extend(rep.warns)
            effective_warns = []
        if rep.ok and not effective_warns and not effective_fails:
            print(f"PASS  {rel}")
            continue
        status = "PASS" if not effective_fails else "FAIL"
        print(f"{status}  {rel}")
        for i in rep.infos:
            print(f"      INFO: {i}")
            total_infos += 1
        for w in effective_warns:
            print(f"      WARN: {w}")
            total_warns += 1
        for x in effective_fails:
            print(f"      FAIL: {x}")
            total_fails += len(effective_fails)
    print("-" * 60)
    strict_txt = " (strict-v3)" if args.strict_v3 else ""
    print(f"الخلاصة{strict_txt}: {len(reports)} ملف، {total_fails} فشل، {total_warns} تحذير، {total_infos} معلومة")
    sys.exit(1 if total_fails else 0)

if __name__ == "__main__":
    main()
