from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication

from database import init_db
from ui.main_window import RecoveryFundMainWindow


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Recovery Fund Manager Professional")
    parser.add_argument("--auto-close-ms", type=int, default=0, help="Close the window automatically after the given milliseconds")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    app = QApplication(sys.argv)
    app.setApplicationName("Recovery Fund Manager Professional")
    app.setOrganizationName("RecoveryFundManager")
    app.setApplicationVersion("0.1.0")

    init_db()

    window = RecoveryFundMainWindow()
    window.show()

    if args.auto_close_ms > 0:
        timer = QTimer(window)
        timer.setSingleShot(True)
        timer.timeout.connect(app.quit)
        timer.start(args.auto_close_ms)

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
