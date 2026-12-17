#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EDUAI Motion Studio v2.6 — générateur des dossiers d'assets U8 (U7 store).

Génère les manifests asset.json + build.py des 22 nouveaux assets issus de
la transformation du manuel SVT 4ème Sciences expérimentales (CNP 2010) :
12 modèles 3D (nouveaux constructeurs v2.6) + 10 diagrammes Remotion.

Usage:
    python scripts/eduai_v26_assets.py            # génère + résumé
    python scripts/eduai_v26_assets.py --dry-run  # liste seulement
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HARVEST = "2026-12-02"
SCHEMA_REL = "../../../../schemas/asset.manifest.schema.json"

BOOK = ("Manuel scolaire SVT 4ème année secondaire — Sciences expérimentales, "
        "CNP Tunisie 2010")

OS = {
    "ap10": ("OpenStax — Anatomy and Physiology 2e, ch.10 The Muscular System",
             "https://openstax.org/books/anatomy-and-physiology-2e/pages/10-introduction"),
    "ap12": ("OpenStax — Anatomy and Physiology 2e, ch.12 Nervous Tissue",
             "https://openstax.org/books/anatomy-and-physiology-2e/pages/12-introduction"),
    "ap20": ("OpenStax — Anatomy and Physiology 2e, ch.20 Blood Vessels and Circulation",
             "https://openstax.org/books/anatomy-and-physiology-2e/pages/20-introduction"),
    "ap21_4": ("OpenStax — Anatomy and Physiology 2e, §21.4 The Adaptive Immune Response: "
               "B Lymphocytes and Antibodies",
               "https://openstax.org/books/anatomy-and-physiology-2e/pages/21-4-the-adaptive-immune-response-b-lymphocytes-and-antibodies"),
    "ap27": ("OpenStax — Anatomy and Physiology 2e, ch.27 The Reproductive System",
             "https://openstax.org/books/anatomy-and-physiology-2e/pages/27-introduction"),
    "bio11": ("OpenStax — Biology 2e, §11.1 The Process of Meiosis",
              "https://openstax.org/books/biology-2e/pages/11-1-the-process-of-meiosis"),
    "bio12": ("OpenStax — Biology 2e, ch.12 Mendel's Experiments and Heredity",
              "https://openstax.org/books/biology-2e/pages/12-introduction"),
    "bio13": ("OpenStax — Biology 2e, ch.13 Modern Understandings of Inheritance",
              "https://openstax.org/books/biology-2e/pages/13-introduction"),
    "bio18": ("OpenStax — Biology 2e, ch.18 Evolution and the Origin of Species",
              "https://openstax.org/books/biology-2e/pages/18-introduction"),
    "bio20": ("OpenStax — Biology 2e, ch.20 Phylogenies and the History of Life",
              "https://openstax.org/books/biology-2e/pages/20-introduction"),
    "bio42_2": ("OpenStax — Biology 2e, §42.2 Adaptive Immune Response",
                "https://openstax.org/books/biology-2e/pages/42-2-adaptive-immune-response"),
    "bio43": ("OpenStax — Biology 2e, ch.43 Animal Reproduction and Development",
              "https://openstax.org/books/biology-2e/pages/43-introduction"),
    "micro6": ("OpenStax — Microbiology, §6.1 Viruses",
               "https://openstax.org/books/microbiology/pages/6-1-viruses"),
}


def book_src(chapter: str, pages: str) -> dict:
    """مرجع الكتاب المدرسي (بلا url — يُدمج تلقائياً في notes لا في sources)."""
    return {"title": f"الكتاب المدرسي SVT 4ème Sciences expérimentales (CNP 2010) — "
                     f"{chapter}، ص {pages}"}


def _sources(src_list):
    """يجمع مصادر https:// فقط (يتطلبها المخطط) — مرجع الكتاب يُدمج في notes."""
    out = []
    for s in src_list:
        if isinstance(s, tuple):
            out.append({"title": s[0], "url": s[1], "publisher": "OpenStax"})
        elif s.get("url", "").startswith("https://"):
            out.append(s)
    return out


# ------------------------------------------------------------- définitions

THREED = [
    # ---- Thème 1 · Chapitre 2 : fonction reproductrice chez la femme
    dict(
        path="humain/appareil-reproducteur-feminin/vue-appareil-feminin",
        id="svt-humain-appareil-feminin",
        title_fr="Appareil génital féminin — vue d'ensemble (utérus, trompes, pavillons, ovaires)",
        title_ar="الجهاز التناسلي الأنثوي — نظرة عامة (رحم، بوقان، مهدبان، مبيضان)",
        chapter="fonction-reproductrice-femme", module="library.reproduction",
        fn="build_female_tract", call="build_female_tract(scale=1.0)",
        camera=((2.6, -4.8, 2.2), (0.0, -0.15, 0.0), 50),
        blend="appareil-feminin.blend", cli="",
        tags=["uterus", "trompes", "ovaires", "pavillon", "vagin", "anatomie-feminine"],
        reuse=[("fonction-reproductrice-femme", ["vue d'ouverture du chapitre 2 — repérage des organes (20 s)"]),
               ("cycle-sexuel", ["support anatomique des follicules et du corps jaune"]),
               ("procreation", ["lieu de la nidation et du développement embryonnaire"])],
        sources=[OS["ap27"], book_src("Chapitre 2 : La fonction reproductrice chez la femme", "26-56")],
        notes="التسميات (رحم/بوق/مبيض...) طبقة Remotion فوق الـ3D — لا نصوص داخل المشهد. المبيضان متوهجان بأخضر biology لأنهما محور الدرس.",
    ),
    dict(
        path="humain/appareil-reproducteur-feminin/ovaire-coupe",
        id="svt-humain-ovaire-coupe",
        title_fr="Coupe d'ovaire — cortex, médulla et succession des stades folliculaires",
        title_ar="مقطع مبيض — القشرة واللب وتعاقب الأطوار الجريبية",
        chapter="fonction-reproductrice-femme", module="library.reproduction",
        fn="build_ovary_section", call="build_ovary_section(scale=1.0)",
        camera=((2.0, -3.8, 1.6), (-0.3, 0.0, 0.0), 55),
        blend="ovaire-coupe.blend", cli="",
        tags=["ovaire", "folliculogenese", "corps-jaune", "cortex", "medulla"],
        reuse=[("fonction-reproductrice-femme", ["activité 3 : la folliculogenèse — lecture des 5 stades du cortex"]),
               ("cycle-sexuel", ["position du follicule mûr au 14ème jour puis du corps jaune"]),
               ("menopause", ["épuisement du stock folliculaire — illustration"])],
        sources=[OS["ap27"], book_src("Chapitre 2 : La fonction reproductrice chez la femme", "28-33")],
        notes="الأطوار الخمسة مرتبة على القشرة بحجم متزايد — البييضات المتوهجة كهرمانياً داخل الأطوار المتأخرة. الجسم الأصفر يميّز ما بعد الإباضة.",
    ),
    dict(
        path="humain/appareil-reproducteur-feminin/follicule-de-graaf",
        id="svt-humain-follicule-de-graaf",
        title_fr="Follicule mûr de De Graaf — thèques, granulosa, antrum et ovocyte I",
        title_ar="جريب دي غراف الناضج — الأغلفة والحبيبات والجوف والبييضة",
        chapter="fonction-reproductrice-femme", module="library.reproduction",
        fn="build_follicle_mature", call="build_follicle_mature(scale=1.0)",
        camera=((2.6, -3.4, 1.5), (0.0, -0.15, 0.0), 55),
        blend="follicule-de-graaf.blend", cli="",
        tags=["follicule-de-graaf", "cumulus-oophorus", "zone-pellucide", "antrum", "theques"],
        reuse=[("fonction-reproductrice-femme", ["schéma annoté du follicule mûr (doc 5b du manuel)"]),
               ("fecondation", ["l'ovocyte II expulsé provient de ce follicule"]),
               ("cycle-sexuel", ["pic LH → rupture du follicule mûr"])],
        sources=[OS["bio43"], book_src("Chapitre 2 : La fonction reproductrice chez la femme", "31-32")],
        notes="مطابق للمخطط 5ب في الكتاب: الأغلفة متتالية بشفافية متدرجة لرؤية التلة البيضية في القلب.",
    ),
    # ---- Thème 1 · Chapitre 3 : la procréation
    dict(
        path="humain/procreation/fecondation",
        id="svt-humain-fecondation",
        title_fr="Fécondation — 4 étapes de l'approche à la réaction corticale",
        title_ar="الإلقاح — أربع مراحل من الاقتراب إلى الردّ القشري",
        chapter="procreation", module="library.reproduction",
        fn="build_fertilization", call="build_fertilization(stage=args.stage, scale=1.0)",
        camera=((2.8, -4.6, 1.8), (0.1, 0.0, 0.0), 55),
        blend="fecondation.blend",
        cli=("--stage", "approach", '("approach", "contact", "fusion", "cortical")'),
        tags=["fecondation", "ovocyte-ii", "zone-pellucide", "corona-radiata", "reaction-corticale"],
        reuse=[("procreation", ["séquence complète de la fécondation en 4 plans successifs (40 s)"]),
               ("fecondation-in-vitro", ["micro-manipulation ICSI — l'ovocyte vu de près"]),
               ("contraception", ["ce que empêchent les contraceptifs — le point de blocage"])],
        sources=[OS["bio43"], book_src("Chapitre 3 : La procréation", "57-64")],
        notes="المرحلة القشرية تعرض الحبيبات القشرية المتوهجة وهي تصدّ النطاف الفائضة — مفتاح شرح أحادية الإلقاح. animate_fertilize(t) متاح للتحريك المتصل.",
    ),
    dict(
        path="humain/procreation/premiers-stades-embryon",
        id="svt-humain-embryon-premiers-stades",
        title_fr="Premiers stades embryonnaires — zygote à blastocyste (5 étapes)",
        title_ar="الأطوار الجنينية الأولى — من البيضة إلى الكيسة الأريمية (5 مراحل)",
        chapter="procreation", module="library.reproduction",
        fn="build_early_embryo", call="build_early_embryo(stage=args.stage, scale=1.0)",
        camera=((1.8, -3.0, 1.3), (0.0, 0.0, 0.0), 60),
        blend="premiers-stades-embryon.blend",
        cli=("--stage", "zygote", '("zygote", "2cell", "4cell", "morula", "blastocyste")'),
        tags=["zygote", "segmentation", "morula", "blastocyste", "nidation"],
        reuse=[("procreation", ["les 5 stades en transition morphing — doc du manuel ch.3"]),
               ("fecondation-in-vitro", ["transfert de l'embryon au stade blastocyste (FIVETE)"]),
               ("diagnostic-prenatal", ["prélèvement sur le blastocyste — amniocentèse"])],
        sources=[OS["bio43"], book_src("Chapitre 3 : La procréation", "57-66")],
        notes="النواوان المشيجيان في طور البيضة متوهجان بلونين مختلفين (كهرماني/أزرق ثلجي) لشرح استرجاع الصيغة 2n=46.",
    ),
    # ---- Thème 4 · Chapitre 1 : tissu nerveux (le neurone existe en U1 — on le récolte ici)
    dict(
        path="humain/systeme-nerveux/neurone",
        id="svt-nerveux-neurone",
        title_fr="Neurone — soma, dendrites, axone myélinisé et terminaisons",
        title_ar="العصبون — جسم الخلية والتغصنات والمحوار المُميليني والنهايات",
        chapter="tissu-nerveux", module="library.cells",
        fn="build_neuron", call="build_neuron(scale=1.0)",
        camera=((3.0, -5.2, 1.8), (0.0, 0.0, 0.2), 55),
        blend="neurone.blend", cli="",
        tags=["neurone", "dendrites", "axone", "myeline", "gaine-schwann"],
        reuse=[("tissu-nerveux", ["structure de la cellule nerveuse — ouverture du thème 4"]),
               ("message-nerveux", ["le trajet dendrite → axone → terminaison"]),
               ("effets-drogues", ["cible des drogues sur le circuit neuronal"])],
        sources=[OS["ap12"], book_src("Chapitre 1 : Le tissu nerveux", "162-173")],
        notes="بنّاء U1 موجود منذ v2.0 — حصاده في المخزن هنا لتغطية الكتاب كاملاً (كل فصل ↔ أصله الجاهز).",
    ),
    dict(
        path="humain/systeme-nerveux/synapse",
        id="svt-nerveux-synapse",
        title_fr="Synapse chimique — 4 états de la transmission (repos → fixation)",
        title_ar="المشبك الكيميائي — أربع حالات للنقل (راحة → تثبيت)",
        chapter="tissu-nerveux", module="library.neuro",
        fn="build_synapse", call="build_synapse(stage=args.stage, scale=1.0)",
        camera=((2.2, -3.9, 1.5), (0.0, 0.0, 0.05), 55),
        blend="synapse.blend",
        cli=("--stage", "resting", '("resting", "arrival", "exocytose", "binding")'),
        tags=["synapse", "vesicules", "neurotransmetteur", "recepteurs", "fente-synaptique"],
        reuse=[("tissu-nerveux", ["transmission synaptique — les 4 états du manuel ch.1"]),
               ("effets-drogues", ["où agissent les drogues : vésicules, récepteurs, recapture"]),
               ("jonction-neuromusculaire", ["pré-requis avant la jonction ch.3"])],
        sources=[OS["ap12"], book_src("Chapitre 1 : Le tissu nerveux", "166-170")],
        notes="حويصلات زجاجية، جزيئات الناقل كهرمانية متوهجة تعبر الشق، والمستقبلات تخضرّ عند التثبيت — ترميز لوني ثابت عبر دروس المحور الرابع.",
    ),
    dict(
        path="humain/systeme-nerveux/jonction-neuromusculaire",
        id="svt-nerveux-jonction-neuromusculaire",
        title_fr="Jonction neuromusculaire — terminaison motrice, ACh et plis sous-neuraux",
        title_ar="المفصل العصبي العضلي — النهاية المحركة والأستيل كولين والأثنات",
        chapter="muscle-squelettique", module="library.neuro",
        fn="build_neuromuscular_junction", call="build_neuromuscular_junction(scale=1.0)",
        camera=((2.8, -5.0, 2.0), (0.0, 0.0, 0.4), 55),
        blend="jonction-neuromusculaire.blend", cli="",
        tags=["jonction-neuromusculaire", "acetylcholine", "plis-sous-neuraux", "motoneurone"],
        reuse=[("muscle-squelettique", ["transmission du message nerveux à la fibre musculaire (ch.3)"]),
               ("effets-drogues", ["curare et myasthénie — blocage des récepteurs ACh"]),
               ("reflexe-myotatique", ["dernier maillon de l'arc réflexe"])],
        sources=[OS["ap10"], book_src("Chapitre 3 : Le fonctionnement du muscle squelettique", "208-218")],
        notes="ثلاث بصلات متفرعة فوق الليف مع أثنات تحت عصبية — مطابق لصور المجهر الإلكتروني في الكتاب.",
    ),
    dict(
        path="humain/systeme-nerveux/sarcomere",
        id="svt-nerveux-sarcomere",
        title_fr="Sarcomère — glissement actine/myosine en deux états (repos/contraction)",
        title_ar="القسيم العضلي — انزلاق الأكتين/الميوسين في حالتي راحة وانقباض",
        chapter="muscle-squelettique", module="library.neuro",
        fn="build_sarcomere", call="build_sarcomere(stage=args.stage, scale=1.0)",
        camera=((3.4, -5.8, 1.8), (0.0, 0.0, 0.0), 55),
        blend="sarcomere.blend",
        cli=("--stage", "rest", '("rest", "contracted")'),
        tags=["sarcomere", "actine", "myosine", "ligne-z", "theorie-filaments-glissants"],
        reuse=[("muscle-squelettique", ["théorie du glissement des filaments — avant/après (ch.3)"]),
               ("energie-musculaire", ["têtes de myosine = ATPases — couplage chimique/mécanique"]),
               ("entrainement-sportif", ["hypertrophie et sarcomères — extension bac"])],
        sources=[OS["ap10"], book_src("Chapitre 3 : Le fonctionnement du muscle squelettique", "218-226")],
        notes="خطّا Z متوهجان أزرقاً، الأكتين سماوي والميوسين بنفسجي عصبي برؤوس كهرمانية — animate_contract(t) يمطط الانزلاق زمنياً.",
    ),
    dict(
        path="humain/systeme-nerveux/arc-reflexe-myotatique",
        id="svt-nerveux-arc-reflexe",
        title_fr="Arc réflexe myotatique — moelle, voie sensitive (Ia) et voie motrice",
        title_ar="قوس المنعكس العضلي — النخاع والمسار الحسي والمسار المحرك",
        chapter="reflexe-myotatique", module="library.neuro",
        fn="build_spinal_reflex_arc", call="build_spinal_reflex_arc(scale=1.0)",
        camera=((2.4, -4.8, 2.2), (-0.1, -0.15, 0.0), 50),
        blend="arc-reflexe-myotatique.blend", cli="",
        tags=["reflexe-myotatique", "moelle-epiniere", "fuseau-neuromusculaire", "corne-dorsale", "corne-ventrale"],
        reuse=[("reflexe-myotatique", ["le circuit complet du réflexe rotulien (ch.2 du thème 4)"]),
               ("tissu-nerveux", ["organisation de la moelle : substance grise/blanche"]),
               ("integration-nerveuse", ["monosynaptique vs polysynaptique — le point de synapse"])],
        sources=[OS["ap12"], book_src("Chapitre 2 : Le réflexe myotatique", "174-207")],
        notes="الفراشة الرمادية داخل المادة البيضاء، المسار الحسي سماوي والمحرك كهرماني والمشبك المركزي مرجاني متوهج — حلقة مغلقّة كما في مخطط الكتاب.",
    ),
    # ---- Thème 2 · Chapitre 2 : génétique humaine
    dict(
        path="genetique/caryotype",
        id="svt-genetique-caryotype",
        title_fr="Caryotype humain — 23 paires ordonnées, paire sexuelle XY ou XX",
        title_ar="النمط النووي البشري — 23 زوجاً مرتبة والزوج الجنسي XY أو XX",
        chapter="genetique-humaine", module="library.genetics",
        fn="build_karyotype", call="build_karyotype(sex=args.sex, scale=1.0)",
        camera=((0.3, -10.5, 3.0), (0.15, 0.0, 0.25), 42),
        blend="caryotype.blend",
        cli=("--sex", "xy", '("xy", "xx")'),
        tags=["caryotype", "chromosomes", "autosomes", "paire-sexuelle", "trisomie"],
        reuse=[("genetique-humaine", ["caryotype normal 46,XY — ouverture du ch.2 thème 2"]),
               ("anomalies-chromosomiques", ["trisomie 21 : ajouter un chromosome à la paire 21"]),
               ("diagnostic-prenatal", ["support de l'amniocentèse — lecture du caryotype"])],
        sources=[OS["bio13"], book_src("Chapitre 2 : La génétique humaine", "113-125")],
        notes="الصفّان 1-12 و13-22+الجنسي، السنتروميرات متوهجة خضراء، وخيار --sex يبدّل XY/XX. معامل show_homing يلوّن الأبوي/الأمي لدروس الطرز.",
    ),
    # ---- Thème 5 · Chapitre 1 : le soi et le non-soi
    dict(
        path="humain/systeme-immunitaire/marqueurs-soi-cmh",
        id="svt-immunite-marqueurs-soi",
        title_fr="Marqueurs du soi — CMH-I (cellule somatique) vs CMH-II (cellule présentatrice)",
        title_ar="معلّقات الذات — CMH-I في الخلية الجسمية مقابل CMH-II في الخلية العارضة",
        chapter="soi-non-soi", module="library.immunity",
        fn="build_mhc_marker", call="build_mhc_marker(kind=args.kind, scale=1.0)",
        camera=((2.0, -3.6, 1.4), (0.0, 0.0, 0.0), 55),
        blend="marqueurs-soi-cmh.blend",
        cli=("--kind", "self", '("self", "apc")'),
        tags=["cmh", "mhc", "marqueurs-du-soi", "antigene", "cellule-presentatrice"],
        reuse=[("soi-non-soi", ["les deux visages du soi : CMH-I partout / CMH-II sur les APC (ch.1 thème 5)"]),
               ("reponse-cellulaire", ["reconnaissance du soi modifié par les LT8"]),
               ("greffe-rejet", ["pourquoi une greffe est rejetée — mismatch CMH"])],
        sources=[OS["ap21_4"], book_src("Chapitre 1 : Le soi et le non soi", "266-281")],
        notes="الببتيد الذاتي أخضر زهادي على CMH-I، والببتيد الغريب مرجاني متوهج على CMH-II — قراءة بصرية فورية للذات/اللاذات.",
    ),
]

DIAGRAMS = [
    dict(
        path="humain/appareil-reproducteur-feminin/cycle-sexuel-feminin",
        id="svt-humain-cycle-sexuel",
        title_fr="Cycle sexuel féminin — courbes hormonales, follicule et endomètre (28 j)",
        title_ar="الدورة الجنسية عند المرأة — منحنيات الهرمونات والجريب وبطانة الرحم (28 يوماً)",
        chapter="fonction-reproductrice-femme", svg="cycle-sexuel-feminin.svg",
        tags=["cycle", "lh", "fsh", "oestrogenes", "progesterone", "endometre", "ovulation"],
        reuse=[("fonction-reproductrice-femme", ["le diagramme de synthèse du double cycle ovarien/utérin"]),
               ("regulation-cycle", ["pic LH au 14ème jour — lien de causalité"]),
               ("contraception", ["où agit la pilule sur ce cycle"])],
        sources=[OS["bio43"], book_src("Chapitre 2 : La fonction reproductrice chez la femme", "34-46")],
        notes="مخطط موسوم RTL بالعربية مع عناوين فرعية فرنسية — منحنيات LH/FSH/الإستروجينات/البروجسترون فوق شريط بطانة الرحم وتعاقب الجريبات.",
    ),
    dict(
        path="humain/procreation/contraception-methodes",
        id="svt-humain-contraception",
        title_fr="Méthodes contraceptives — mécanismes et efficacité comparée",
        title_ar="وسائل منع الحمل — الآليات ومقارنة الفعالية",
        chapter="procreation", svg="contraception-methodes.svg",
        tags=["contraception", "preservatif", "pilule", "diu", "sterilet", "mode-daction"],
        reuse=[("procreation", ["inventaire des méthodes et leur point d'action (ch.3)"]),
               ("hygiene-sexuelle", ["préservatif : double protection contraception + IST"])],
        sources=[OS["bio43"], book_src("Chapitre 3 : La procréation", "67-72")],
        notes="كل وسيلة في بطاقة: الآلية + ملاحظة صحية — مقارنة RTL منظمة عمودياً.",
    ),
    dict(
        path="humain/procreation/procreation-medicale",
        id="svt-humain-pma",
        title_fr="Procréation médicalement assistée — étapes de la FIVETE",
        title_ar="الإخصاب طبي المساعد — مراحل الإلقاح في الأنبوب ونقل الجنين",
        chapter="procreation", svg="procreation-medicale.svg",
        tags=["fivete", "fiv", "pma", "sterilite", "transfert-embryon"],
        reuse=[("procreation", ["les 5 étapes de la FIVETE — doc du manuel ch.3"]),
               ("bioethique", ["débat éthique autour de la PMA — ouverture"])],
        sources=[OS["bio43"], book_src("Chapitre 3 : La procréation", "73-80")],
        notes="مسار من 5 محطات مرقمة (تحريض → سحب → إلقاح مخبري → زرع → نقل) بمفردات عربية/فرنسية.",
    ),
    dict(
        path="genetique/brassage-genetique",
        id="svt-genetique-brassage",
        title_fr="Brassage génétique — crossing-over et échiquier de croisement",
        title_ar="الخزم الوراثي — التصالب والمقعد التزاوجي (التصالب البيني والبيني)",
        chapter="brassage-information-genetique", svg="brassage-genetique.svg",
        tags=["brassage", "crossing-over", "meiose", "echiquier", "dihybridisme", "drosophile"],
        reuse=[("brassage-information-genetique", ["croisement témoin + échiquier 4x4 (ch.1 thème 2)"]),
               ("linkage", ["carte factorielle et centimorgan — recombinaison"])],
        sources=[OS["bio11"], book_src("Chapitre 1 : Le brassage de l'information génétique", "83-112")],
        notes="لوحتان: التصالب البيني (crossing-over خلال المرحلة الأولى) ثم مقعد تزاوجي ملون بالطرز الظاهرية والوراثية.",
    ),
    dict(
        path="genetique/arbre-genealogique",
        id="svt-genetique-arbre-genealogique",
        title_fr="Arbre généalogique — transmission autosomique récessive (3 générations)",
        title_ar="الشجرة العائلية — انتقال صفة جسمية متنحية عبر ثلاثة أجيال",
        chapter="genetique-humaine", svg="arbre-genealogique.svg",
        tags=["arbre-genealogique", "pedigree", "autosomal", "recessif", "consanguinite"],
        reuse=[("genetique-humaine", ["lecture d'un pedigree — convention carré/cercle (ch.2)"]),
               ("consanguinite", ["mariage entre apparentés et risque de maladie récessive"]),
               ("conseil-genetique", ["calcul de risque à partir de l'arbre"])],
        sources=[OS["bio12"], book_src("Chapitre 2 : La génétique humaine", "126-135")],
        notes="ثلاثة أجيال برموز دولية (مربع=ذكر، دائرة=أنثى، مصمت=مصاب، منقّط=حامل) مع مفتاح قراءة عربي.",
    ),
    dict(
        path="evolution/arbre-phylogenetique",
        id="svt-evolution-phylogenie",
        title_fr="Arbre phylogénétique — parentés, homologies et spéciation",
        title_ar="الشجرة التطورية — القرب التطوري والتماثلات والتنوع النوعي",
        chapter="evolution-biologique", svg="arbre-phylogenetique.svg",
        tags=["phylogenie", "arbre", "homologie", "speciation", "selection-naturelle"],
        reuse=[("evolution-biologique", ["le thème 3 complet en un schéma : ancêtre commun → espèces"]),
               ("anatomie-comparee", ["membre antérieur des vertébrés — homologie de structure"]),
               ("selection-naturelle", ["mécanisme de la spéciation — illustration"])],
        sources=[OS["bio18"], OS["bio20"], book_src("Thème 3 : L'évolution biologique", "141-160")],
        notes="شجرة متفرعة من سلف مشترك مع عقد أحداث (اشتراك صفة/تنوع نوعي) — أقصى اليمين الزمن الحالي.",
    ),
    dict(
        path="humain/systeme-nerveux/potentiel-action",
        id="svt-nerveux-potentiel-action",
        title_fr="Potentiel d'action — les 4 phases de la dépolarisation au retour au repos",
        title_ar="كمون العمل — المراحل الأربع من الاستقطاب إلى العودة للراحة",
        chapter="tissu-nerveux", svg="potentiel-action.svg", type="chart",
        tags=["potentiel-action", "depolarisation", "repolarisation", "canaux-na", "canaux-k"],
        reuse=[("tissu-nerveux", ["enregistrement du PA — les 4 phases du manuel ch.1 thème 4"]),
               ("message-nerveux", ["codage en fréquence — loi tout ou rien"]),
               ("anesthesie", ["blocage des canaux Na — extension"])],
        sources=[OS["ap12"], book_src("Chapitre 1 : Le tissu nerveux", "168-172")],
        notes="منحنى mV/ ms بأربع مناطق ملونة مع عتبة −55 mV وكمون راحة −70 mV — قيم مطابقة للكتاب.",
    ),
    dict(
        path="humain/systeme-cardiovasculaire/regulation-pression-arterielle",
        id="svt-cardio-regulation-pression",
        title_fr="Régulation de la pression artérielle — baroréflexe en boucle fermée",
        title_ar="تنظيم الضغط الدموي — المنعكس الضاغط في حلقة مغلقة",
        chapter="regulation-pression-arterielle", svg="regulation-pression-arterielle.svg",
        tags=["pression-arterielle", "baroreflexe", "bulbe", "coeur", "vasomotricite", "retroaction"],
        reuse=[("regulation-pression-arterielle", ["schéma fonctionnel du baroréflexe (ch.4 thème 4)"]),
               ("hypertension", ["hygiène cardiovasculaire — quand la boucle est déréglée"])],
        sources=[OS["ap20"], book_src("Chapitre 4 : La régulation de la pression artérielle", "227-248")],
        notes="حلقة مغلقة: مستقبلات (جيوب سباتية) → مركز بصلي → قلب/أوعية → ضغط → رجوع سالب — بألوان التنظيم المعتمدة.",
    ),
    dict(
        path="humain/systeme-immunitaire/reponse-immunitaire-deux-voies",
        id="svt-immunite-reponse-deux-voies",
        title_fr="Réponse immunitaire spécifique — les deux voies humorale et cellulaire",
        title_ar="الاستجابة المناعية النوعية — المساران الخلطي والخلووي",
        chapter="deroulement-reponse-immunitaire", svg="reponse-immunitaire-deux-voies.svg",
        tags=["reponse-immunitaire", "voie-humorale", "voie-cellulaire", "lt4", "interleukines", "cooperation"],
        reuse=[("deroulement-reponse-immunitaire", ["schéma de synthèse du ch.3 thème 5 : coopération LT4/LB/LT8"]),
               ("vaccination", ["mémoire immunitaire au bout des deux voies"]),
               ("vihsida", ["ce que casse le VIH : la cellule pivot LT4"])],
        sources=[OS["bio42_2"], OS["ap21_4"], book_src("Chapitre 3 : Le déroulement de la réponse immunitaire spécifique", "306-326")],
        notes="LT4 في القلب يغذي المسارين: LB → بلازموسيت → أجسام مضادة (خلطي)، وLT8 → تحلل الخلايا المصابة (خلووي).",
    ),
    dict(
        path="humain/systeme-immunitaire/cycle-vih",
        id="svt-immunite-cycle-vih",
        title_fr="Cycle du VIH — de la fixation CD4 au bourgeonnement (9 étapes)",
        title_ar="دورة فيروس العوز المناعي — من التثبت على CD4 إلى التبرعم (9 مراحل)",
        chapter="dysfonctionnement-immunitaire", svg="cycle-vih.svg",
        tags=["vih", "sida", "lt4", "cd4", "transcriptase-inverse", "provirus", "bourgeonnement"],
        reuse=[("dysfonctionnement-immunitaire", ["le doc 5 du manuel ch.4 thème 5 — cycle de multiplication"]),
               ("depistage", ["séropositivité : anticorps anti-VIH détectables"]),
               ("prevention", ["modes de transmission — points de rupture du cycle"])],
        sources=[OS["micro6"], book_src("Chapitre 4 : Le dysfonctionnement du système immunitaire", "330-336")],
        notes="دورة من 9 محطات على خلية LT4: تثبّت CD4 → دخول → نسخ عكسي → تكامل (بروفيروس) → نسخ → ترجمة → تجميع → تبرعم — كما في وثيقة الكتاب.",
    ),
]


# ------------------------------------------------------------- build.py

def build_py_tpl(a: dict) -> str:
    stage_lines = ""
    if a["cli"]:
        arg, default, choices = a["cli"]
        stage_lines = f'''
    parser.add_argument("{arg}", default="{default}",
                        choices={choices},
                        help="الوضعية الابتدائية للأصل")
'''
    return f'''# -*- coding: utf-8 -*-
"""U7 · v2.6 — بناء الأصل «{a["title_fr"]}» ({a["id"]}).

الاستعمال:
    blender --background --python build.py              # يحفظ {a["blend"]}
    blender --background --python build.py -- --preview  # + معاينة preview.png
    blender --background --python build.py -- --preview --engine cycles  # CPU/RDP بلا GPU

يستدعي البنّاء البارامتري الجاهز: engines/blender/{a["module"].replace("library.", "library/")}.py → {a["fn"]}
"""
import argparse
import os
import sys
from pathlib import Path

import bpy


def studio_root():
    for p in Path(__file__).resolve().parents:
        if (p / "engines" / "blender" / "library" / "organs.py").exists():
            return p
    raise SystemExit("[eduai] جذر الاستوديو غير موجود — ضع build.py تحت library/")


ROOT = studio_root()
sys.path.insert(0, str(ROOT / "engines" / "blender"))

from eduai_materials import render_still, set_world_background, setup_camera, setup_three_point_lighting  # noqa: E402
from {a["module"]} import {a["fn"]}  # noqa: E402


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--engine", choices=("eevee", "cycles"),
                        default=os.environ.get("EDUAI_ENGINE", "eevee"),
                        help="cycles = رندر على المعالج — يعمل في RDP/الأجهزة الافتراضية بلا GPU")
    parser.add_argument("--res", type=int, default=100,
                        help="مقياس دقة المعاينة بالمئة (50 = نصف الدقة، أسرع)"){stage_lines}
    args = parser.parse_args(argv)

    asset = {a["call"]}
    set_world_background()
    setup_camera(location={a["camera"][0]}, target={a["camera"][1]}, focal_length={a["camera"][2]})
    setup_three_point_lighting()

    out = Path(__file__).resolve().parent
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "{a["blend"]}"))
    print("[eduai] objects:", ", ".join(asset["objects"].keys()))

    if args.preview:
        render_still(out / "preview.png", engine=args.engine, resolution_scale=args.res)


if __name__ == "__main__":
    main()
'''


def _book_append(a: dict) -> str:
    """يستخرج مرجع الكتاب (dict بلا url) ويعيده كجملة تذييل للملاحظات."""
    for s in a["sources"]:
        if isinstance(s, dict) and not s.get("url"):
            return s["title"]
    return ""


def manifest_3d(a: dict) -> dict:
    cmd = "blender --background --python build.py -- --preview"
    if a["cli"]:
        cmd += f" {a['cli'][0]} {a['cli'][1]}"
    return {
        "$schema": SCHEMA_REL,
        "id": a["id"],
        "title": {"fr": a["title_fr"], "ar": a["title_ar"]},
        "domain": "svt",
        "chapter": a["chapter"],
        "type": "3d-model",
        "engine": "blender",
        "version": "1.0.0",
        "status": "review",
        "style": "hybrid",
        "level": ["4eme-sciences-experimentales"],
        "curriculum": "SVT 4ème Sciences expérimentales (Tunisie) — " + a["chapter"].replace("-", " "),
        "tags": a["tags"],
        "builder": {
            "file": "build.py",
            "library": f"engines/blender/{a['module'].replace('.', '/')}.py",
            "function": a["fn"],
            "params": {},
            "buildCommand": cmd,
        },
        "files": {"build": "build.py", "model": a["blend"], "preview": "preview.png"},
        "reuseFor": [{"video": v, "roles": r} for v, r in a["reuse"]],
        "sources": _sources(a["sources"]),
        "review": {"status": "pending"},
        "origin": {"lesson": a["chapter"], "harvested": HARVEST},
        "notes": a["notes"] + " · " + _book_append(a),
    }


def manifest_diagram(a: dict) -> dict:
    return {
        "$schema": SCHEMA_REL,
        "id": a["id"],
        "title": {"fr": a["title_fr"], "ar": a["title_ar"]},
        "domain": "svt",
        "chapter": a["chapter"],
        "type": a.get("type", "diagram"),
        "engine": "remotion",
        "version": "1.0.0",
        "status": "review",
        "style": "hybrid",
        "level": ["4eme-sciences-experimentales"],
        "curriculum": "SVT 4ème Sciences expérimentales (Tunisie) — " + a["chapter"].replace("-", " "),
        "tags": a["tags"],
        "asset": {"file": a["svg"], "format": "svg",
                  "viewBox": "0 0 1920 1080", "rtl": True},
        "files": {"build": a["svg"]},
        "reuseFor": [{"video": v, "roles": r} for v, r in a["reuse"]],
        "sources": _sources(a["sources"]),
        "review": {"status": "pending"},
        "origin": {"lesson": a["chapter"], "harvested": HARVEST},
        "notes": a["notes"] + " · " + _book_append(a),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    created = 0
    for a in THREED:
        d = ROOT / "library" / "svt" / a["path"]
        if args.dry_run:
            print(f"[dry] {d.relative_to(ROOT)}")
            continue
        d.mkdir(parents=True, exist_ok=True)
        (d / "asset.json").write_text(
            json.dumps(manifest_3d(a), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (d / "build.py").write_text(build_py_tpl(a), encoding="utf-8")
        created += 1

    for a in DIAGRAMS:
        d = ROOT / "library" / "svt" / a["path"]
        if args.dry_run:
            print(f"[dry] {d.relative_to(ROOT)} ({a['svg']})")
            continue
        d.mkdir(parents=True, exist_ok=True)
        (d / "asset.json").write_text(
            json.dumps(manifest_diagram(a), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        created += 1

    print(f"[eduai v2.6] {created} assets générés dans library/svt/ "
          f"({len(THREED)} modèles 3D + {len(DIAGRAMS)} diagrammes)")


if __name__ == "__main__":
    main()
