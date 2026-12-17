"""Rig Core - Action-based lazy loading for consumer rigs

Consumer rigs get the core module via:
    core = actions.user.rig_core()

Then build class hierarchies at runtime in app.register("ready").
"""

from talon import Module

mod = Module()

# rig_core_scheduler's default. A bare `return None` compiles as an empty
# body, which Talon refuses to run
CRON = None


@mod.action_class
class Actions:
    def rig_core():
        """Get rig-core module with all base classes and utilities"""
        from . import src
        return src

    def rig_core_scheduler() -> object:
        """Where rig timers run, None for Talon's cron. A package with a clock
        of its own overrides it: after(ms, fn) and interval(ms, fn) give a
        job, cancel(job). fn may run on any thread."""
        return CRON
