"""Where a rig's timers run: its frame loop, debounces, waits. Talon's cron,
unless a scheduler is set with `scheduler_set`.

A scheduler has `after(ms, fn)` and `interval(ms, fn)`, each giving a job,
and `cancel(job)`. `fn` may run on any thread: the rig takes its own lock.
A job is cancelled by the scheduler that made it, so a swap leaves earlier
jobs where they are.
"""


def _talon(ms) -> str:
    return f"{int(ms)}ms" if ms == int(ms) else f"{ms}ms"


class _Cron:
    def after(self, ms, fn):
        from talon import cron
        return cron.after(_talon(ms), fn)

    def interval(self, ms, fn):
        from talon import cron
        return cron.interval(_talon(ms), fn)

    def cancel(self, job):
        from talon import cron
        cron.cancel(job)


CRON = _Cron()
_scheduler = None


class Job:
    __slots__ = ("by", "job")

    def __init__(self, by, job):
        self.by = by
        self.job = job


def scheduler_set(scheduler=None):
    """Rig timers from now on run on `scheduler`, None for cron"""
    global _scheduler
    _scheduler = scheduler


def scheduler():
    return _scheduler or CRON


def ms(duration) -> float:
    """A number of ms, or a Talon duration: "16ms", "1s" """
    if isinstance(duration, str):
        if duration.endswith("ms"):
            return float(duration[:-2])
        if duration.endswith("s"):
            return float(duration[:-1]) * 1000
        return float(duration)
    return float(duration)


def after(duration, fn) -> Job:
    by = scheduler()
    return Job(by, by.after(ms(duration), fn))


def interval(duration, fn) -> Job:
    by = scheduler()
    return Job(by, by.interval(ms(duration), fn))


def cancel(job):
    if job is not None:
        job.by.cancel(job.job)
