"""
Custom runserver command – automatically starts Tailwind CSS dev watcher
alongside the Django development server.

Usage:
    python manage.py runserver          # starts tailwind dev + django server
    python manage.py runserver 0:8080   # works with all normal runserver args
"""
import os
import sys
import subprocess

from django.core.management.commands.runserver import Command as RunserverCommand


class Command(RunserverCommand):
    help = "Starts the Django dev server with Tailwind CSS auto-rebuild"

    def handle(self, *args, **options):
        # ── Launch tailwind dev watcher in background ───────────────
        self.stdout.write(self.style.NOTICE("→ Starting Tailwind CSS watcher..."))

        try:
            tailwind_proc = subprocess.Popen(
                [sys.executable, "manage.py", "tailwind", "dev"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                preexec_fn=os.setpgrp if hasattr(os, "setpgrp") else None,
            )
        except FileNotFoundError:
            self.stdout.write(self.style.WARNING(
                "  tailwind dev command not found – skipping. "
                "Run `python manage.py tailwind install` first."
            ))
            tailwind_proc = None

        try:
            # ── Start the normal Django runserver ───────────────────
            super().handle(*args, **options)
        finally:
            # ── Clean up tailwind process on shutdown ───────────────
            if tailwind_proc is not None:
                try:
                    tailwind_proc.terminate()
                    tailwind_proc.wait(timeout=5)
                except Exception:
                    tailwind_proc.kill()
                self.stdout.write(self.style.NOTICE("→ Tailwind watcher stopped."))
