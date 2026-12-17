import json, os, subprocess, sys
from datetime import datetime

ROOT = r"E:\eduai-motion-studio-v3.8.1"
LESSON = os.path.join(ROOT, "output", "creation-cours-en-ligne")
SCENES_DIR = os.path.join(LESSON, "scenes")
RENDER_DIR = os.path.join(LESSON, "render", "scenes")
LOG = os.path.join(LESSON, "render", "render_log.txt")
ENGINES = os.path.join(ROOT, "engines", "remotion2d")

os.makedirs(RENDER_DIR, exist_ok=True)

sb = json.load(open(os.path.join(LESSON, "storyboard.json"), encoding="utf-8"))

log_lines = []
def log(msg):
    print(msg)
    log_lines.append(msg)

log(f"=== DÉBUT RENDU COMPLET {datetime.now()} ===")
log(f"Nombre de scènes à rendre: {len(sb['scenes'])}")

failures = []
results = []

for s in sb["scenes"]:
    sid = s["id"]
    # Trouver le dossier de la scène (préfixe Sxx-)
    matches = [d for d in os.listdir(SCENES_DIR)
               if os.path.isdir(os.path.join(SCENES_DIR, d)) and d.startswith(f"{sid}-")]
    if not matches:
        log(f"--- {sid} : AUCUN DOSSIER TROUVÉ ---")
        failures.append(sid)
        results.append((sid, "Aucun dossier", None, None))
        continue
    folder = os.path.join(SCENES_DIR, matches[0])
    sj_path = os.path.join(folder, "scene.json")
    data = json.load(open(sj_path, encoding="utf-8"))
    rc = data.get("renderCommand", "")
    if not rc:
        log(f"--- {sid} : AUCUN renderCommand ---")
        failures.append(sid)
        results.append((sid, "Aucun renderCommand", None, None))
        continue
    # Le renderCommand est "cd engines/remotion2d && npx remotion render ..."
    # On extrait la partie après "cd engines/remotion2d && "
    npx_part = rc
    if rc.startswith("cd engines/remotion2d && "):
        npx_part = rc[len("cd engines/remotion2d && "):]
    
    out_path = os.path.join(RENDER_DIR, f"{sid}.mp4")
    logfile = out_path + ".render.log"
    
    log(f"--- {sid} : {os.path.basename(folder)} ---")
    log(f"CMD: {npx_part}")
    
    try:
        with open(logfile, "w", encoding="utf-8") as lf:
            proc = subprocess.run(
                npx_part, shell=True, cwd=ENGINES,
                stdout=lf, stderr=subprocess.STDOUT,
                timeout=900
            )
        code = proc.returncode
        if code == 0 and os.path.exists(out_path):
            size = os.path.getsize(out_path)
            log(f"OK {sid} - {size} octets")
            results.append((sid, "OK", size, None))
        else:
            log(f"ECHEC {sid} - code sortie {code}")
            failures.append(sid)
            results.append((sid, f"ECHEC code {code}", None, None))
    except subprocess.TimeoutExpired:
        log(f"ECHEC {sid} - TIMEOUT (>15 min)")
        failures.append(sid)
        results.append((sid, "TIMEOUT", None, None))
    except Exception as e:
        log(f"EXCEPTION {sid} - {e}")
        failures.append(sid)
        results.append((sid, f"EXCEPTION {e}", None, None))

log(f"=== FIN RENDU {datetime.now()} ===")
if failures:
    log(f"ÉCHECS: {', '.join(failures)}")
    sys.exit(1)
else:
    log("TOUTES LES SCÈNES RENDUES AVEC SUCCÈS")
    sys.exit(0)
