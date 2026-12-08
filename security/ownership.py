#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OWNERSHIP / ANTI-REBRAND / TAMPER-EVIDENCE LAYER
================================================

Owner: Hafiz Muhammed Huzaifa Shamim (HMHS)
Product: Hemomemo AI - Ultra-People

Yeh module 100% local hai. Koi network/API/cloud nahi.

Kya karta hai:
  1. HMHS ownership fingerprint (har UI/output me dikhta hai).
  2. Critical files ka SHA-256 manifest + HMAC seal (tamper-evident).
  3. Owner-key lock: sirf owner branding/watermark/re-seal control kar sakta.
  4. Generated videos par HMHS watermark + metadata.
  5. Official/unverified copy detect karta hai.

Sach: offline software ko 100% immutable nahi banaya ja sakta. Lekin is layer
ke baghair koi copy "official" nahi kehlati; naam badalne par seal toot jati
hai aur app khud MODIFIED/UNOFFICIAL flag karti hai. Legal license bhi hai.
"""

import base64
import hashlib
import hmac
import json
import os
import sys
import time
import uuid
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

# ---------------------------------------------------------------------
# OWNER IDENTITY (single source of truth)
# ---------------------------------------------------------------------

OWNER_NAME = "Hafiz Muhammed Huzaifa Shamim"
OWNER_SHORT = "HMHS"
OWNER_EMAIL = "laptopshampoo@gmail.com"
OWNER_INSTAGRAM = "huzaifa_464"
OWNER_SITE = "https://hmhsgame.netlify.app"

PRODUCT = "Hemomemo AI"
EDITION = "Ultra-People"
VERSION = "5.2.0"
LICENSE_NAME = "HMHS Proprietary License (future versions); v5.2.0 and earlier MIT"
COPYRIGHT = "Copyright (c) 2026 Hafiz Muhammed Huzaifa Shamim (HMHS)"

OFFICIAL_SITE = "https://hemomemo-ai.netlify.app"
OFFICIAL_REPO = "https://github.com/noity0/hemomemo-ai"
OFFICIAL_RELEASES = OFFICIAL_REPO + "/releases"

# Build-seal secret (obfuscated in 3 parts). This is NOT the owner key.
# Owner key alag hoti hai aur sirf owner ke paas hoti hai.
_S1 = "32eb733e6a9118032dab"
_S2 = "aff5365430d3143f0336b3"
_S3 = "bc9f1884a0b565a519c655"

# Critical files: inka hash manifest me band hota hai.
CRITICAL_FILES = [
    "model/generate.py",
    "core/owner.py",
    "linking/connection_system.py",
    "video/ultra_video_engine.py",
    "video/text_to_video_ai.py",
    "server/hemomemo_server.py",
    "knowledge/quran_guard.py",
    "knowledge/hadith_guard.py",
    "security/ownership.py",
    "LICENSE",
    "QANOON.md",
    "README.md",
    "VERSION.txt",
    "owner_data.txt",
    "model/model_card.json",
]

ATTRIBUTION_FILES = [
    "core/owner.py",
    "LICENSE",
    "README.md",
    "QANOON.md",
    "model/model_card.json",
]

# ---------------------------------------------------------------------
# PATHS (EXE-safe)
# ---------------------------------------------------------------------

def _app_root() -> str:
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


ROOT = os.path.abspath(_app_root())
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

SECURITY_DIR = os.path.join(ROOT, "security")
MANIFEST_PATH = os.path.join(SECURITY_DIR, "integrity.json")
OWNER_LOCK_PATH = os.path.join(SECURITY_DIR, "owner.lock.json")
OWNER_SETTINGS_PATH = os.path.join(SECURITY_DIR, "owner_settings.json")
OWNER_CERT_DIR = os.path.join(SECURITY_DIR, "owner_certificates")


def _meipass() -> Optional[str]:
    return getattr(sys, "_MEIPASS", None)


def _resource_path(rel: str) -> str:
    """Pehle EXE ke apne folder me, phir bundled _MEIPASS me."""
    p = os.path.join(ROOT, rel)
    if os.path.exists(p):
        return p
    mp = _meipass()
    if mp:
        p2 = os.path.join(mp, rel)
        if os.path.exists(p2):
            return p2
    return p


def _read_json(path: str) -> Dict[str, Any]:
    try:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, dict) else {}
    except Exception:
        pass
    return {}


def _write_json(path: str, data: Dict[str, Any]) -> bool:
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        os.replace(tmp, path)
        return True
    except Exception:
        return False


def _sha256_file(path: str) -> Optional[str]:
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                h.update(chunk)
        return h.hexdigest()
    except Exception:
        return None


def _canonical(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def _build_secret() -> bytes:
    try:
        return bytes.fromhex(_S1 + _S2 + _S3)
    except Exception:
        return b"hemomemo-hmhs-local-seal"


def _seal(payload: Dict[str, Any]) -> str:
    return hmac.new(_build_secret(), _canonical(payload),
                    hashlib.sha256).hexdigest()


def _verify_seal(payload: Dict[str, Any], seal: str) -> bool:
    try:
        return hmac.compare_digest(_seal(payload), str(seal))
    except Exception:
        return False


# ---------------------------------------------------------------------
# FINGERPRINT
# ---------------------------------------------------------------------

_FINGERPRINT_CACHE: Optional[str] = None


def fingerprint() -> str:
    """Stable owner fingerprint: HMHS-XXXX-XXXX-XXXX."""
    global _FINGERPRINT_CACHE
    if _FINGERPRINT_CACHE:
        return _FINGERPRINT_CACHE
    raw = "|".join([
        OWNER_NAME, PRODUCT, EDITION, VERSION,
        "HMHS-SEAL-2026", OFFICIAL_REPO,
    ])
    h = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12].upper()
    _FINGERPRINT_CACHE = "HMHS-%s-%s-%s" % (h[0:4], h[4:8], h[8:12])
    return _FINGERPRINT_CACHE


def branding_line() -> str:
    return "%s - Made by %s (%s)" % (PRODUCT, OWNER_NAME, OWNER_SHORT)


def short_brand() -> str:
    return "%s by %s" % (PRODUCT, OWNER_SHORT)


def copyright_line() -> str:
    return "%s | %s" % (COPYRIGHT, LICENSE_NAME)


def code_footer(lang: Optional[str] = None) -> str:
    """Chat code-block ke neeche attribution line (code ke bahar)."""
    return "\n\n%s | Made by %s (%s) | %s" % (
        PRODUCT, OWNER_NAME, OWNER_SHORT, fingerprint())


def code_comment(lang: Optional[str] = None) -> str:
    """Agar kabhi code ke andar comment chahiye ho."""
    l = (lang or "").lower()
    text = "Made by %s (%s) - %s" % (OWNER_NAME, OWNER_SHORT, PRODUCT)
    if l in ("html", "xml", "svg"):
        return "<!-- %s -->" % text
    if l == "css":
        return "/* %s */" % text
    if l in ("sql",):
        return "-- %s" % text
    if l in ("python", "py", "bash", "sh", "yaml", "yml", "toml", "ps1"):
        return "# %s" % text
    return "// %s" % text


# ---------------------------------------------------------------------
# OWNER KEY / LOCK
# ---------------------------------------------------------------------

_UNLOCKED_UNTIL = 0.0
_UNLOCKED_AT = 0.0
_PBKDF2_ITERATIONS = 600000


def owner_lock_path() -> str:
    p = os.path.join(SECURITY_DIR, "owner.lock.json")
    if os.path.exists(p):
        return p
    mp = _meipass()
    if mp:
        p2 = os.path.join(mp, "security", "owner.lock.json")
        if os.path.exists(p2):
            return p2
    return p


def owner_lock_info() -> Dict[str, Any]:
    data = _read_json(owner_lock_path())
    if not data:
        return {"exists": False}
    return {
        "exists": True,
        "owner": data.get("owner", OWNER_NAME),
        "fingerprint": data.get("fingerprint", fingerprint()),
        "iterations": data.get("iterations", _PBKDF2_ITERATIONS),
        "created_at": data.get("created_at", ""),
        "hint": data.get("hint", ""),
    }


def verify_owner_key(key: str) -> bool:
    """Owner key ko PBKDF2 se verify karo (plaintext kabhi store nahi)."""
    if not key or len(key.strip()) < 8:
        return False
    data = _read_json(owner_lock_path())
    if not data:
        return False
    try:
        salt = bytes.fromhex(str(data.get("salt", "")))
        iterations = int(data.get("iterations", _PBKDF2_ITERATIONS))
        expected = str(data.get("hash", ""))
        got = hashlib.pbkdf2_hmac(
            "sha256", key.strip().encode("utf-8"), salt, iterations).hex()
        return hmac.compare_digest(got, expected)
    except Exception:
        return False


def unlock_owner(key: str, hours: float = 8.0) -> Dict[str, Any]:
    """Owner mode unlock karo (sirf is process ke liye)."""
    global _UNLOCKED_UNTIL, _UNLOCKED_AT
    if verify_owner_key(key):
        now = time.time()
        _UNLOCKED_UNTIL = now + max(0.1, float(hours)) * 3600.0
        _UNLOCKED_AT = now
        return {
            "success": True,
            "owner_unlocked": True,
            "expires_in_hours": hours,
            "fingerprint": fingerprint(),
            "message": "Owner mode ON - full control unlocked.",
        }
    return {
        "success": False,
        "owner_unlocked": False,
        "message": "Owner key ghalat hai. Original HMHS key use karein.",
    }


def lock_owner() -> Dict[str, Any]:
    global _UNLOCKED_UNTIL, _UNLOCKED_AT
    _UNLOCKED_UNTIL = 0.0
    _UNLOCKED_AT = 0.0
    return {"success": True, "owner_unlocked": False,
            "message": "Owner mode OFF."}


def is_owner_unlocked() -> bool:
    return time.time() < _UNLOCKED_UNTIL


def owner_mode_info() -> Dict[str, Any]:
    remaining = max(0.0, _UNLOCKED_UNTIL - time.time())
    return {
        "unlocked": is_owner_unlocked(),
        "remaining_seconds": int(remaining),
        "remaining_hours": round(remaining / 3600.0, 2),
        "unlocked_at": (datetime.fromtimestamp(_UNLOCKED_AT).isoformat()
                        if _UNLOCKED_AT else ""),
    }


def _make_owner_lock(key: str, hint: str = "") -> Dict[str, Any]:
    salt = os.urandom(16)
    h = hashlib.pbkdf2_hmac(
        "sha256", key.encode("utf-8"), salt, _PBKDF2_ITERATIONS).hex()
    data = {
        "format": "hemomemo-owner-lock",
        "version": 1,
        "owner": OWNER_NAME,
        "owner_short": OWNER_SHORT,
        "fingerprint": fingerprint(),
        "salt": salt.hex(),
        "iterations": _PBKDF2_ITERATIONS,
        "hash": h,
        "hint": hint,
        "created_at": datetime.now().isoformat(),
    }
    ok = _write_json(OWNER_LOCK_PATH, data)
    return {"success": ok, "lock": {k: v for k, v in data.items()
                                    if k not in ("salt", "hash")}}


def set_owner_key(new_key: str, hint: str = "") -> Dict[str, Any]:
    """Owner key rotate karo. Sirf owner mode me."""
    if not is_owner_unlocked():
        return {"success": False,
                "message": "Pehle owner mode unlock karein."}
    new_key = (new_key or "").strip()
    if len(new_key) < 16:
        return {"success": False,
                "message": "Naya key kam az kam 16 characters ka ho."}
    res = _make_owner_lock(new_key, hint)
    if res.get("success"):
        res["message"] = ("Owner key change ho gayi. Naya key abhi save "
                          "karein - dobara nahi dikhegi.")
    return res


def generate_owner_key() -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    groups = []
    for _ in range(4):
        groups.append("".join(
            alphabet[b % len(alphabet)] for b in os.urandom(4)))
    return "HMHS-OWNER-" + "-".join(groups)


def rotate_owner_key() -> Dict[str, Any]:
    """Naya random owner key banao aur lock update karo."""
    if not is_owner_unlocked():
        return {"success": False,
                "message": "Pehle owner mode unlock karein."}
    key = generate_owner_key()
    res = set_owner_key(key, hint="rotated by owner")
    res["new_key"] = key
    return res


# ---------------------------------------------------------------------
# OWNER SETTINGS (watermark etc.)
# ---------------------------------------------------------------------

_DEFAULT_SETTINGS = {
    "watermark": True,
    "strict_integrity": True,
    "branding_locked": True,
    "updated_at": "",
}


def owner_settings() -> Dict[str, Any]:
    data = dict(_DEFAULT_SETTINGS)
    data.update(_read_json(OWNER_SETTINGS_PATH))
    return data


def watermark_enabled() -> bool:
    try:
        return bool(owner_settings().get("watermark", True))
    except Exception:
        return True


def set_watermark(enabled: bool) -> Dict[str, Any]:
    if not is_owner_unlocked():
        return {"success": False,
                "message": "Watermark sirf owner mode me badal sakta hai."}
    data = owner_settings()
    data["watermark"] = bool(enabled)
    data["updated_at"] = datetime.now().isoformat()
    ok = _write_json(OWNER_SETTINGS_PATH, data)
    return {"success": ok, "watermark": bool(enabled),
            "message": "Watermark ON" if enabled else "Watermark OFF"}


# ---------------------------------------------------------------------
# INTEGRITY MANIFEST / TAMPER EVIDENCE
# ---------------------------------------------------------------------

_INTEGRITY_CACHE: Optional[Dict[str, Any]] = None
_INTEGRITY_CACHE_AT = 0.0
_INTEGRITY_TTL = 60.0


def _manifest_file() -> str:
    p = os.path.join(SECURITY_DIR, "integrity.json")
    if os.path.exists(p):
        return p
    mp = _meipass()
    if mp:
        p2 = os.path.join(mp, "security", "integrity.json")
        if os.path.exists(p2):
            return p2
    return p


def seal_manifest(exe_path: Optional[str] = None,
                  require_owner: bool = True) -> Dict[str, Any]:
    """Critical files + EXE ka naya sealed manifest likho.

    Sirf owner mode me (ya owner_tool.py ke zariye owner key ke sath).
    Build ke BAAD chalayein taake final EXE ka hash bhi shamil ho.
    """
    if require_owner and not is_owner_unlocked():
        return {"success": False,
                "message": "Manifest seal sirf owner mode me hota hai."}

    files: Dict[str, str] = {}
    missing: List[str] = []
    for rel in CRITICAL_FILES:
        p = _resource_path(rel)
        if os.path.isfile(p):
            h = _sha256_file(p)
            if h:
                files[rel] = h
            else:
                missing.append(rel)
        else:
            missing.append(rel)

    exe_hash = ""
    exe_name = ""
    if exe_path and os.path.isfile(exe_path):
        exe_hash = _sha256_file(exe_path) or ""
        exe_name = os.path.basename(exe_path)
    elif getattr(sys, "frozen", False):
        exe_hash = _sha256_file(sys.executable) or ""
        exe_name = os.path.basename(sys.executable)

    payload = {
        "format": "hemomemo-owner-manifest",
        "version": 2,
        "product": PRODUCT,
        "edition": EDITION,
        "app_version": VERSION,
        "owner": OWNER_NAME,
        "owner_short": OWNER_SHORT,
        "fingerprint": fingerprint(),
        "license": LICENSE_NAME,
        "official_site": OFFICIAL_SITE,
        "official_repo": OFFICIAL_REPO,
        "generated_at": datetime.now().isoformat(),
        "files": files,
        "missing": missing,
        "exe_sha256": exe_hash,
        "exe_name": exe_name,
    }
    out = dict(payload)
    out["seal"] = _seal(payload)
    ok = _write_json(MANIFEST_PATH, out)
    global _INTEGRITY_CACHE, _INTEGRITY_CACHE_AT
    _INTEGRITY_CACHE = None
    _INTEGRITY_CACHE_AT = 0.0
    return {
        "success": ok,
        "manifest": MANIFEST_PATH,
        "files": len(files),
        "missing": missing,
        "exe_sha256": exe_hash,
        "seal": out["seal"],
    }


def _attribution_check() -> Tuple[bool, List[str]]:
    """Kya HMHS attribution critical files me maujood hai?"""
    missing: List[str] = []
    for rel in ATTRIBUTION_FILES:
        p = _resource_path(rel)
        if not os.path.isfile(p):
            missing.append(rel)
            continue
        try:
            with open(p, "r", encoding="utf-8", errors="replace") as f:
                text = f.read().lower()
            ok = ("hmhs" in text or "huzaifa" in text
                  or "hafiz muhammed" in text)
            if not ok:
                missing.append(rel)
        except Exception:
            missing.append(rel)
    return (not missing), missing


def verify_integrity(force: bool = False) -> Dict[str, Any]:
    """Manifest + file hashes + EXE hash verify karo (cached 60s)."""
    global _INTEGRITY_CACHE, _INTEGRITY_CACHE_AT
    now = time.time()
    if (not force and _INTEGRITY_CACHE is not None
            and (now - _INTEGRITY_CACHE_AT) < _INTEGRITY_TTL):
        return dict(_INTEGRITY_CACHE)

    base: Dict[str, Any] = {
        "owner": OWNER_NAME,
        "owner_short": OWNER_SHORT,
        "fingerprint": fingerprint(),
        "product": PRODUCT,
        "app_version": VERSION,
        "license": LICENSE_NAME,
        "official_site": OFFICIAL_SITE,
        "official_repo": OFFICIAL_REPO,
        "checked_at": datetime.now().isoformat(),
        "modified": [],
        "missing": [],
        "checked": 0,
        "seal_ok": False,
        "exe_ok": None,
        "attribution_ok": False,
        "attribution_missing": [],
        "state": "unsealed",
        "official": False,
    }

    mpath = _manifest_file()
    manifest = _read_json(mpath)
    if not manifest:
        ok, miss = _attribution_check()
        base["attribution_ok"] = ok
        base["attribution_missing"] = miss
        base["message"] = ("Koi sealed manifest nahi mila - ye development/"
                           "unverified copy hai. Official package ke sath "
                           "security/integrity.json hota hai.")
        _INTEGRITY_CACHE, _INTEGRITY_CACHE_AT = dict(base), now
        return base

    payload = {k: v for k, v in manifest.items() if k != "seal"}
    seal_ok = _verify_seal(payload, manifest.get("seal", ""))
    base["seal_ok"] = bool(seal_ok)
    base["manifest"] = mpath
    base["generated_at"] = manifest.get("generated_at", "")

    files = manifest.get("files") or {}
    if isinstance(files, dict):
        for rel, expected in files.items():
            p = _resource_path(str(rel))
            if not os.path.isfile(p):
                base["missing"].append(str(rel))
                continue
            got = _sha256_file(p)
            base["checked"] += 1
            if not got or not hmac.compare_digest(str(got), str(expected)):
                base["modified"].append(str(rel))

    exe_expected = str(manifest.get("exe_sha256") or "")
    if exe_expected and getattr(sys, "frozen", False):
        got = _sha256_file(sys.executable)
        base["exe_ok"] = bool(got and hmac.compare_digest(got, exe_expected))
    elif exe_expected:
        base["exe_ok"] = None  # source run - EXE check applicable nahi

    attr_ok, attr_miss = _attribution_check()
    base["attribution_ok"] = bool(attr_ok)
    base["attribution_missing"] = attr_miss

    if not seal_ok:
        base["state"] = "invalid"
        base["message"] = ("Manifest seal TOOT gayi hai - kisi ne file ya "
                           "manifest tamper ki hai. Ye official HMHS build "
                           "nahi hai.")
    elif base["modified"] or base["missing"] or base["exe_ok"] is False:
        base["state"] = "modified"
        base["message"] = ("Files badli gayi hain / EXE tampered hai. Ye "
                           "official HMHS build nahi hai.")
    elif not attr_ok:
        base["state"] = "modified"
        base["message"] = ("HMHS attribution hata di gayi hai. Ye official "
                           "build nahi hai.")
    else:
        base["state"] = "official"
        base["message"] = ("Official HMHS build verified - owner fingerprint "
                           "match hai.")
    base["official"] = bool(base["state"] == "official")

    _INTEGRITY_CACHE, _INTEGRITY_CACHE_AT = dict(base), now
    return base


# ---------------------------------------------------------------------
# STATUS / CERTIFICATE
# ---------------------------------------------------------------------

def status(force_integrity: bool = False) -> Dict[str, Any]:
    integ = verify_integrity(force=force_integrity)
    lock = owner_lock_info()
    mode = owner_mode_info()
    return {
        "owner": OWNER_NAME,
        "owner_short": OWNER_SHORT,
        "owner_email": OWNER_EMAIL,
        "owner_site": OWNER_SITE,
        "fingerprint": fingerprint(),
        "product": PRODUCT,
        "edition": EDITION,
        "app_version": VERSION,
        "license": LICENSE_NAME,
        "copyright": COPYRIGHT,
        "official_site": OFFICIAL_SITE,
        "official_repo": OFFICIAL_REPO,
        "branding": branding_line(),
        "integrity": integ,
        "state": integ.get("state", "unsealed"),
        "official": bool(integ.get("official")),
        "owner_lock_exists": bool(lock.get("exists")),
        "owner_unlocked": bool(mode.get("unlocked")),
        "owner_mode": mode,
        "watermark": watermark_enabled(),
        "local_only": True,
    }


def quick_status(force_integrity: bool = False) -> Dict[str, Any]:
    return status(force_integrity=force_integrity)


def owner_certificate() -> Dict[str, Any]:
    payload = {
        "format": "hemomemo-owner-certificate",
        "version": 1,
        "owner": OWNER_NAME,
        "owner_short": OWNER_SHORT,
        "owner_email": OWNER_EMAIL,
        "fingerprint": fingerprint(),
        "product": PRODUCT,
        "edition": EDITION,
        "app_version": VERSION,
        "license": LICENSE_NAME,
        "official_site": OFFICIAL_SITE,
        "official_repo": OFFICIAL_REPO,
        "statement": (
            "Hemomemo AI is created, owned and controlled by Hafiz Muhammed "
            "Huzaifa Shamim (HMHS). Any copy that removes this attribution "
            "or changes the owner name is an unauthorized modified copy."
        ),
        "issued_at": datetime.now().isoformat(),
    }
    out = dict(payload)
    out["seal"] = _seal(payload)
    return out


def verify_certificate(cert: Dict[str, Any]) -> bool:
    try:
        payload = {k: v for k, v in cert.items() if k != "seal"}
        return _verify_seal(payload, cert.get("seal", ""))
    except Exception:
        return False


def export_certificate(path: Optional[str] = None) -> Optional[str]:
    try:
        if not path:
            os.makedirs(OWNER_CERT_DIR, exist_ok=True)
            path = os.path.join(
                OWNER_CERT_DIR,
                "HMHS-owner-certificate-%s.json"
                % datetime.now().strftime("%Y%m%d-%H%M%S"))
        _write_json(path, owner_certificate())
        return path
    except Exception:
        return None


# ---------------------------------------------------------------------
# VIDEO OWNERSHIP (watermark + metadata)
# ---------------------------------------------------------------------

def video_metadata() -> Dict[str, str]:
    return {
        "title": "%s - Made by %s (%s)" % (PRODUCT, OWNER_NAME, OWNER_SHORT),
        "artist": OWNER_NAME,
        "album_artist": OWNER_NAME,
        "composer": OWNER_NAME,
        "comment": ("%s | %s | %s | %s"
                    % (COPYRIGHT, LICENSE_NAME, fingerprint(),
                       OFFICIAL_SITE)),
        "copyright": COPYRIGHT,
        "encoder": "%s %s" % (PRODUCT, VERSION),
        "description": ("Official Hemomemo AI video. Owner: %s (%s). "
                        "Fingerprint: %s." % (OWNER_NAME, OWNER_SHORT,
                                              fingerprint())),
    }


def watermark_frame(frame):
    """Bottom-right subtle HMHS watermark (OpenCV, no font file needed)."""
    if not watermark_enabled():
        return frame
    try:
        import cv2
        h, w = frame.shape[:2]
        text = "HMHS"
        scale = max(0.35, min(w, h) / 2200.0)
        thickness = max(1, int(round(scale * 2)))
        (tw, th), _ = cv2.getTextSize(
            text, cv2.FONT_HERSHEY_SIMPLEX, scale, thickness)
        x = max(6, w - tw - max(10, w // 90))
        y = max(th + 6, h - max(8, h // 55))
        # shadow
        cv2.putText(frame, text, (x + 1, y + 1),
                    cv2.FONT_HERSHEY_SIMPLEX, scale, (0, 0, 0),
                    thickness + 2, cv2.LINE_AA)
        # text
        cv2.putText(frame, text, (x, y),
                    cv2.FONT_HERSHEY_SIMPLEX, scale, (245, 245, 245),
                    thickness, cv2.LINE_AA)
    except Exception:
        pass
    return frame


def sidecar_ownership() -> Dict[str, Any]:
    return {
        "owner": OWNER_NAME,
        "owner_short": OWNER_SHORT,
        "fingerprint": fingerprint(),
        "product": PRODUCT,
        "app_version": VERSION,
        "license": LICENSE_NAME,
        "copyright": COPYRIGHT,
        "official_site": OFFICIAL_SITE,
        "official_repo": OFFICIAL_REPO,
        "watermark": watermark_enabled(),
    }


# ---------------------------------------------------------------------
# OWNER DATA FILE (core/owner.py ke liye)
# ---------------------------------------------------------------------

def owner_data() -> Dict[str, Any]:
    return {
        "name": OWNER_NAME,
        "short": OWNER_SHORT,
        "email": OWNER_EMAIL,
        "instagram": OWNER_INSTAGRAM,
        "site": OWNER_SITE,
        "product": PRODUCT,
        "edition": EDITION,
        "version": VERSION,
        "fingerprint": fingerprint(),
        "license": LICENSE_NAME,
        "official_site": OFFICIAL_SITE,
        "official_repo": OFFICIAL_REPO,
        "statement": (
            "Hemomemo AI's original code, model and documentation are the "
            "work of Hafiz Muhammed Huzaifa Shamim (HMHS). Future versions "
            "are proprietary; v5.2.0 and earlier remain under the MIT "
            "License. Third-party components keep their own licenses."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(status(force_integrity=True), indent=2,
                     ensure_ascii=False))
