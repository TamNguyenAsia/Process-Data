"""
Keeps the app waiting until the login is done, and uses that time to import the libraries. Nothing in here belongs to the app: anybody can read it.
    wait()     start.py stands here until open()
    open()     called by index.html when the files of the app are in place
"""
import asyncio
import importlib
import importlib.machinery
import pathlib
import zipfile

HERE = pathlib.Path("/home/pyodide")
FIRST = ["numpy", "pandas", "plotly.graph_objects", "plotly.graph_objs._figure"]                                      # the first page cannot do without them
LATER = ["pyreadstat", "openpyxl", "python_calamine", "lxml.etree", "xlsxwriter", "pptx.chart.data"]                  # reading and writing files: only as long as nobody is waiting
door = asyncio.Event()
done = []
_code = {}


async def wait():
    for names in (FIRST, LATER):
        for n in names:
            if n in done or names is LATER and door.is_set():
                continue
            try:
                importlib.import_module(n)
            except Exception:                                              # the app says it better when it really needs the library
                pass
            done.append(n)
            await asyncio.sleep(0)                                         # let the files of the app come in between
    await door.wait()


def open():
    """The files are here. pyc.zip holds the app already compiled (tests/version.py); Python checks each one against its source and compiles anew what does not fit."""
    ready = HERE / "pyc.zip"
    if ready.exists():
        try:
            with zipfile.ZipFile(ready) as z:
                z.extractall(HERE / "__pycache__")
        except (OSError, zipfile.BadZipFile):
            pass
        ready.unlink()
    importlib.invalidate_caches()
    door.set()


def code():
    if "app" not in _code:
        _code["app"] = importlib.machinery.SourceFileLoader("app", str(HERE / "app.py")).get_code("app")
    return _code["app"]
