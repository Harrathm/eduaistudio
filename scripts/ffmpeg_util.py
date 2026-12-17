#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.2 — أداة اكتشاف ffmpeg/ffprobe المشتركة
================================================================
مشكلة متكررة على ويندوز: سكربتات الإتقان/التصدير تستدعي "ffmpeg" من PATH
فقط، وأحياناً يكون FFmpeg مثبتاً عبر winget أو داخل node_modules دون أن
يصل إلى PATH في جلسة PowerShell الحالية — فيفشل الأمر برسالة غامضة.

هذه الوحدة تبحث بالترتيب:
  1) PATH العادي (shutil.which)
  2) روابط winget: %LOCALAPPDATA%\\Microsoft\\WinGet\\Links\\ffmpeg.exe
     وحزم Gyan.FFmpeg تحت %LOCALAPPDATA%\\Microsoft\\WinGet\\Packages
  3) ffmpeg-static / ffprobe-static داخل node_modules (إن وُجدت)

الاستعمال من أي سكربت في الاستوديو:

    from ffmpeg_util import FFMPEG, FFPROBE   # بعد sys.path.insert لمجلد scripts
    subprocess.run([FFMPEG, "-y", ...])

مستوحى من تقنية wezz-2d-story (ffmpeg_util.py / ffmpeg_util.mjs).
"""
import glob
import os
import shutil

_HERE = os.path.dirname(os.path.abspath(__file__))


def _find_in_node_modules(name):
    """يبحث عن ffmpeg-static / ffprobe-static في node_modules للمشروع."""
    ext = ".exe" if os.name == "nt" else ""
    for root in (os.getcwd(), os.path.dirname(_HERE)):
        if name == "ffmpeg":
            cand = os.path.join(root, "node_modules", "ffmpeg-static", "ffmpeg" + ext)
            if os.path.isfile(cand):
                return cand
        else:
            for cand in glob.glob(
                    os.path.join(root, "node_modules", "ffprobe-static",
                                 "bin", "**", "ffprobe" + ext), recursive=True):
                if os.path.isfile(cand):
                    return cand
    return None


def _find_winget(name):
    """روابط/حزم winget على ويندوز — تُرى حتى لو لم تُحدَّث PATH بعد التثبيت."""
    if os.name != "nt":
        return None
    local_appdata = os.environ.get("LOCALAPPDATA", "")
    if not local_appdata:
        return None
    link = os.path.join(local_appdata, "Microsoft", "WinGet", "Links", name + ".exe")
    if os.path.isfile(link):
        return link
    for hit in glob.glob(os.path.join(local_appdata, "Microsoft", "WinGet",
                                      "Packages", "Gyan.FFmpeg*", "**",
                                      name + ".exe"), recursive=True):
        if os.path.isfile(hit):
            return hit
    return None


def get_bin(name):
    """يعيد المسار الكامل لأداة ffmpeg/ffprobe، أو الاسم المجرد إن لم يجدها."""
    found = shutil.which(name)
    if found:
        return found
    return _find_in_node_modules(name) or _find_winget(name) or name


FFMPEG = get_bin("ffmpeg")
FFPROBE = get_bin("ffprobe")


def available():
    """هل ffmpeg قابل للاستدعاء فعلاً؟ (يُستعمل في الرسائل التشخيصية)"""
    import subprocess
    try:
        proc = subprocess.run([FFMPEG, "-version"], capture_output=True, timeout=10)
        return proc.returncode == 0
    except (OSError, ValueError):
        return False
