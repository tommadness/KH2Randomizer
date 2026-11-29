"""
Entry point for the packaged builds. The same executable
serves as both the main app and the updater (via --updater), so the bundle doesn't need to
carry a second copy of Python and Qt for a separate updater executable.
"""
import sys

if __name__ == "__main__":
    if "--updater" in sys.argv:
        import updater
        updater.main()
    else:
        import localUI
        localUI.main()
