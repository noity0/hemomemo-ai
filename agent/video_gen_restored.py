# -*- coding: utf-8 -*-
"""Compatibility shim for the legacy restored video engine.

The original decompiled source could not be recovered because the bytecode was
compiled for Python 3.12, which the decompiler did not support. The active and
maintained engine lives in :mod:`agent.video_gen`; this module re-exports its
public API so older package metadata and imports keep working.
"""

try:
    from agent.video_gen import *  # noqa: F401,F403
except Exception:
    # Keep this module importable even in minimal packaging contexts.
    pass
