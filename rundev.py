#!/usr/bin/env python
"""
Custom management command: build Tailwind CSS then start the dev server.

Usage:
    python manage.py rundev          # builds tailwind once, then runs server
    python manage.py rundev --watch  # builds tailwind + starts dev watcher, then runs server
"""
import subprocess
import sys
import os


def main():
    # Ensure we're in the right directory
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir)

    watch = '--watch' in sys.argv

    print("→ Building Tailwind CSS...")
    result = subprocess.run(
        [sys.executable, 'manage.py', 'tailwind', 'build'],
        cwd=base_dir,
    )
    if result.returncode != 0:
        print("✗ Tailwind build failed!")
        sys.exit(1)

    if watch:
        print("→ Starting Tailwind dev watcher in background...")
        subprocess.Popen(
            [sys.executable, 'manage.py', 'tailwind', 'dev'],
            cwd=base_dir,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

    print("→ Starting Django development server...")
    subprocess.run([sys.executable, 'manage.py', 'runserver', '0.0.0.0:8000'], cwd=base_dir)


if __name__ == '__main__':
    main()
