# -*- mode: python ; coding: utf-8 -*-

# Windows build: a single onefile executable. main.py dispatches --updater to the updater UI,
# so there is no separate updater executable bundled inside.

import os, glob, shutil

from PyInstaller.utils.hooks import collect_data_files

for root, dirs, files in os.walk(DISTPATH):
    for f in files:
        os.unlink(os.path.join(root, f))
    for d in dirs:
        shutil.rmtree(os.path.join(root, d))


def build_datas_recursive(paths):
  datas = []
  
  for path in paths:
    for filename in glob.iglob(path, recursive=True):
      if os.path.isfile(filename):
        dest_dirname = os.path.dirname(filename)
        if dest_dirname == "":
          dest_dirname = "."
        
        data_entry = (filename, dest_dirname)
        datas.append(data_entry)
        print(data_entry)
  
  return datas


a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=build_datas_recursive([
        'UI/**/*.*',
        'UI/*.*',
        'static/**/*.*',
        'static/*.*',
        'presets/*.*',
        'Module/icon.png',
        'extracted_data.zip'
       ]) + collect_data_files('kh2fmbr'),  # data files only; the code itself goes in the PYZ
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        # Only reachable through requests/urllib3's optional pyOpenSSL support; the stdlib ssl module is used instead.
        'cryptography', 'OpenSSL', '_cffi_backend',
        # Build tooling, pulled in by a PyInstaller runtime hook.
        'setuptools', 'pkg_resources',
        # AVIF codec (~4 MB); the randomizer never reads or writes AVIF images.
        'PIL._avif', 'PIL.AvifImagePlugin',
        'tkinter',
    ],
    noarchive=False,
)

# Files PyInstaller collects that this app doesn't need. Matched against the path inside the bundle;
# entries ending in "/" drop the whole folder.
UNUSED_BUNDLE_FILES = (
    # Software OpenGL fallback; the UI is plain Qt Widgets and never uses OpenGL.
    'PySide6/opengl32sw.dll',
    # PDF image-format plugin and the Qt PDF library it loads.
    'PySide6/Qt6Pdf.dll',
    'PySide6/plugins/imageformats/qpdf.dll',
    # Virtual keyboard input plugin, and the Qt Quick/QML libraries it drags in.
    'PySide6/plugins/platforminputcontexts/',
    'PySide6/Qt6VirtualKeyboard.dll',
    'PySide6/Qt6Quick.dll',
    'PySide6/Qt6Qml.dll',
    'PySide6/Qt6QmlModels.dll',
    'PySide6/Qt6QmlMeta.dll',
    'PySide6/Qt6QmlWorkerScript.dll',
    # Platform plugins other than the normal Windows one.
    'PySide6/plugins/platforms/qdirect2d.dll',
    'PySide6/plugins/platforms/qminimal.dll',
    'PySide6/plugins/platforms/qoffscreen.dll',
    # Qt's own UI translations; the app never installs a QTranslator.
    'PySide6/translations/',
    # Better STT binaries are read from kh2fmbr's identical copy (see Module/seedmod.py).
    'static/better_stt/B_EX100.mset',
    'static/better_stt/B_EX100_SR.mset',
    'static/better_stt/F_TT010.mset',
    'static/better_stt/P_EX110.mset',
    'static/better_stt/W_EX010_RX.mset',
    'static/better_stt/trinity_zz.bar',
)


def _is_needed(entry):
    dest = entry[0].replace('\\', '/')
    for unused in UNUSED_BUNDLE_FILES:
        if dest == unused or (unused.endswith('/') and dest.startswith(unused)):
            print('excluding', dest)
            return False
    return True


a.binaries = [entry for entry in a.binaries if _is_needed(entry)]
a.datas = [entry for entry in a.datas if _is_needed(entry)]

rando_pyz = PYZ(a.pure)
exe = EXE(
    rando_pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='KH2.Randomizer',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='rando.ico'
)

#shutil.make_archive('Kingdom Hearts II Final Mix Randomizer', 'zip', DISTPATH)
