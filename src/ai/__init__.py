#!/usr/bin/env python3
"""
AI Module for FRP Freedom
Provides AI-powered device analysis and intelligent bypass recommendations
"""

from .ai_engine import AIEngine, DeviceProfile

__all__ = ['AIEngine', 'DeviceProfile', 'AINotificationSystem']


def __getattr__(name):
    # Import the tkinter-backed notification system lazily so that importing
    # AI/bypass logic (e.g. BypassManager) does not require a display or Tk.
    if name == 'AINotificationSystem':
        from .notification_system import AINotificationSystem
        return AINotificationSystem
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
