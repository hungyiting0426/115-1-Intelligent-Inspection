from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parent;build=root/'重新封裝'/'build';dist=root/'重新封裝'/'dist'
build.mkdir(parents=True,exist_ok=True)
spec=build/'flowgate.spec'
text=f'''# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_data_files, collect_submodules, collect_delvewheel_libs_directory
camera_datas,camera_binaries=collect_delvewheel_libs_directory('cv2_enumerate_cameras')
datas = camera_datas+collect_data_files('ultralytics') + [(r"{root/'weights/yolo11m.pt'}",'weights'),(r"{root/'test_media/input.mp4'}",'test_media'),(r"{root/'resources/app.ico'}",'resources')]
a = Analysis([r"{root/'desktop.py'}"], pathex=[r"{root}"], binaries=camera_binaries, datas=datas, hiddenimports=collect_submodules('ultralytics')+['cv2_enumerate_cameras.windows_backend','cv2_enumerate_cameras._windows_backend','lap','torchvision.ops','tzdata'], hookspath=[], hooksconfig={{}}, runtime_hooks=[], excludes=['tkinter','IPython','pytest','notebook','PySide6.QtQml','PySide6.QtQuick','PySide6.QtWebEngineCore','PySide6.QtWebEngineWidgets'], noarchive=False)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='工地人流', debug=False, bootloader_ignore_signals=False, strip=False, upx=False, console=False, icon=r"{root/'resources/app.ico'}")
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name='工地人流')
'''
spec.write_text(text,encoding='utf-8')
print('Building native portable application...',flush=True)
subprocess.run([sys.executable,'-m','PyInstaller','--noconfirm','--distpath',str(dist),'--workpath',str(build/'build'),str(spec)],check=True)
print('BUILD_COMPLETE',dist/'工地人流/工地人流.exe',flush=True)
