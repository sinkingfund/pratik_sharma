"""Compatibility command: updates all image folders, including the galleries."""
import runpy
from pathlib import Path
runpy.run_path(str(Path(__file__).with_name('update-images.py')), run_name='__main__')
