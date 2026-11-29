"""
Helpers for code that needs to behave differently across operating systems.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Optional

from Class.exceptions import GeneratorException


def is_windows() -> bool:
    return sys.platform == "win32"


def is_linux() -> bool:
    return sys.platform.startswith("linux")


def running_as_bundle() -> bool:
    """True when running from a PyInstaller bundle rather than from source."""
    return hasattr(sys, "_MEIPASS")


def new_instance_environment() -> dict:
    env = dict(os.environ)
    env["PYINSTALLER_RESET_ENVIRONMENT"] = "1"
    return env


def appimage_path() -> Optional[Path]:
    """Path of the running AppImage (Linux only; set by the AppImage runtime)."""
    path = os.environ.get("APPIMAGE")
    return Path(path) if path else None


def application_data_directory() -> Path:
    """Returns the stable directory used for mutable application data."""
    if is_linux():
        xdg_data_home = os.environ.get("XDG_DATA_HOME")
        base = Path(xdg_data_home).expanduser() if xdg_data_home else Path.home() / ".local" / "share"
        return base / "kh2randomizer"
    return Path.cwd()


def initialize_application_data_directory() -> Path:
    """
    Selects a stable, writable working directory for mutable application data.

    The existing application stores configuration, presets, autosaves, overrides, and
    extracted data relative to the working directory. Preserve that behavior on Windows,
    while preventing Linux desktop/AppImage launches from writing into an arbitrary or
    read-only launch directory.
    """
    data_directory = application_data_directory()
    if is_linux():
        data_directory.mkdir(parents=True, exist_ok=True)
        os.chdir(data_directory)
    return data_directory


def no_window_flags() -> int:
    """subprocess creation flags that suppress a console window on Windows."""
    return subprocess.CREATE_NO_WINDOW if is_windows() else 0


def open_folder(path):
    """Opens a folder in the OS file manager."""
    from PySide6.QtCore import QUrl
    from PySide6.QtGui import QDesktopServices
    QDesktopServices.openUrl(QUrl.fromLocalFile(str(path)))


def prepare_qt_environment():
    """
    Call before creating the QApplication. On Linux, pick a platform theme (unless the
    user configured one) so file dialogs use the desktop's native file picker instead
    of Qt's built-in one, which inherits the app stylesheet. GTK-based desktops get the
    gtk3 theme, which talks to GTK directly and doesn't need the xdg-desktop-portal
    daemon; everything else goes through the portal.
    """
    if not is_linux() or os.environ.get("QT_QPA_PLATFORMTHEME"):
        return

    desktop = ":".join([
        os.environ.get("XDG_CURRENT_DESKTOP", ""),
        os.environ.get("DESKTOP_SESSION", ""),
    ]).lower()
    gtk_desktops = ("gnome", "cinnamon", "mate", "xfce", "unity", "budgie", "lxde")
    if any(name in desktop for name in gtk_desktops):
        os.environ["QT_QPA_PLATFORMTHEME"] = "gtk3"
    else:
        os.environ["QT_QPA_PLATFORMTHEME"] = "xdgdesktopportal"


def wine_available() -> bool:
    return shutil.which("wine") is not None


def ensure_windows_exe_runnable():
    """Raises a GeneratorException if Windows executables can't run on this system."""
    if not is_windows() and not wine_available():
        raise GeneratorException(
            "Running Windows tools (such as the OpenKH tools) on this system requires"
            " Wine, which was not found. Install wine using your distribution's package"
            " manager and try again."
        )


def windows_exe_command(exe_path, args: list) -> list:
    """
    Command list that runs a Windows executable on the current platform (natively on
    Windows, through wine elsewhere). Wine exposes absolute Unix paths via its Z:
    drive, so path arguments need no translation.
    """
    command = [str(exe_path)] + [str(arg) for arg in args]
    if is_windows():
        return command
    ensure_windows_exe_runnable()
    return ["wine"] + command


def _openkh_tool_launcher_in(tool_dir: Path, tool_name: str) -> Optional[list]:
    """
    Same resolution rules as openkh_tool_launcher, but scoped to a single directory;
    returns None instead of raising an exception when tool_name isn't found there at all.
    """
    exe = tool_dir / f"{tool_name}.exe"
    if is_windows():
        return [str(exe)] if exe.is_file() else None

    native = tool_dir / tool_name
    if native.is_file() and os.access(native, os.X_OK):
        return [str(native)]

    dll = tool_dir / f"{tool_name}.dll"
    if dll.is_file() and shutil.which("dotnet") is not None:
        # OpenKH releases target an older .NET; roll forward to whatever is installed
        return ["dotnet", "--roll-forward", "LatestMajor", str(dll)]

    if exe.is_file():
        if wine_available():
            return ["wine", str(exe)]
        raise GeneratorException(
            f"Found {tool_name} in the OpenKH folder, but no way to run it on this"
            " system. Install the .NET runtime (dotnet) or Wine and try again."
        )

    return None


def openkh_tool_launcher(openkh_path: Path, tool_name: str) -> list:
    """
    Command prefix that runs the given OpenKH tool (e.g. "OpenKh.Command.Bar") on the
    current platform; append the tool's arguments to it. On Windows this is the .exe.
    Elsewhere, prefers a native Linux build of the tool, then the framework-dependent
    .dll via the dotnet runtime, then the .exe through wine.

    Looks directly in openkh_path first, then in an "Apps" subfolder of it, since
    newer OpenKH releases moved the tools there; this keeps older extracted releases
    (tools directly in openkh_path) working unchanged.
    """
    for tool_dir in (openkh_path, openkh_path / "Apps"):
        result = _openkh_tool_launcher_in(tool_dir, tool_name)
        if result is not None:
            return result

    raise GeneratorException(f"No {tool_name} found in the OpenKH folder.")


def fs_relative(data_path: str) -> Path:
    """Converts a backslash-separated archive-internal path to a relative Path."""
    return Path(data_path.replace("\\", "/"))


def path_from_config_value(value: str) -> Path:
    """
    Interprets a path read from a config file. On Linux, translates Wine-style paths
    (Z:\\home\\...) that tools previously running under Wine may have written, since
    wine's Z: drive maps to the filesystem root.
    """
    if not is_windows() and len(value) >= 2 and value[0] in "Zz" and value[1] == ":":
        return Path(value[2:].replace("\\", "/"))
    return Path(value)
