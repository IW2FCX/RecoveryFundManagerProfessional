from __future__ import annotations

from pathlib import Path

import pandas as pd
import pyqtgraph as pg
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QVBoxLayout,
    QWidget,
)

from services.portfolio_service import build_dashboard_snapshot


class RecoveryFundMainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Recovery Fund Manager Professional")
        self.resize(1400, 900)
        self._setup_ui()

    def _setup_ui(self) -> None:
        self._apply_theme()
        central = QWidget(self)
        self.setCentralWidget(central)

        container = QHBoxLayout(central)
        container.setContentsMargins(0, 0, 0, 0)
        container.setSpacing(0)

        sidebar = QFrame(self)
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(270)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(24, 24, 24, 24)
        sidebar_layout.setSpacing(16)

        title = QLabel("Recovery Fund Manager")
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        title.setStyleSheet("color: #f2f6ff;")

        subtitle = QLabel("Professional control center")
        subtitle.setStyleSheet("color: #8ca1c0;")

        sidebar_layout.addWidget(title)
        sidebar_layout.addWidget(subtitle)
        sidebar_layout.addSpacing(20)

        nav_items = ["Dashboard", "Portfolio", "Recoveries", "Reports", "Settings"]
        nav_list = QListWidget(self)
        nav_list.setObjectName("navList")
        nav_list.setFixedHeight(260)
        nav_list.setSpacing(6)
        nav_list.setSelectionMode(QListWidget.SelectionMode.SingleSelection)
        for item_text in nav_items:
            item = QListWidgetItem(item_text)
            item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter)
            nav_list.addItem(item)
        nav_list.setCurrentRow(0)
        sidebar_layout.addWidget(nav_list)
        sidebar_layout.addStretch(1)

        content = QWidget(self)
        content.setObjectName("content")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(24, 24, 24, 24)
        content_layout.setSpacing(18)

        header = QFrame(self)
        header.setObjectName("headerCard")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(20, 16, 20, 16)

        header_title = QLabel("Operations Overview")
        header_title.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        header_title.setStyleSheet("color: #f2f6ff;")

        header_summary = QLabel("Live view of fund activity and recovery performance")
        header_summary.setStyleSheet("color: #8ca1c0;")

        header_layout.addWidget(header_title)
        header_layout.addStretch(1)
        header_layout.addWidget(header_summary)
        content_layout.addWidget(header)

        dashboard = self._build_dashboard_page()
        content_layout.addWidget(dashboard)

        container.addWidget(sidebar)
        container.addWidget(content)

    def _build_dashboard_page(self) -> QWidget:
        page = QWidget(self)
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(0, 0, 0, 0)
        page_layout.setSpacing(16)

        cards = QWidget(self)
        cards_layout = QHBoxLayout(cards)
        cards_layout.setSpacing(12)

        snapshot = build_dashboard_snapshot()
        for title, value in snapshot.items():
            card = QFrame(self)
            card.setObjectName("metricCard")
            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(16, 16, 16, 16)
            label = QLabel(title)
            label.setStyleSheet("color: #8ca1c0; font-size: 12px;")
            amount = QLabel(value)
            amount.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
            amount.setStyleSheet("color: #f2f6ff;")
            card_layout.addWidget(label)
            card_layout.addWidget(amount)
            cards_layout.addWidget(card)

        page_layout.addWidget(cards)

        plot_container = QFrame(self)
        plot_container.setObjectName("panel")
        plot_layout = QVBoxLayout(plot_container)
        plot_layout.setContentsMargins(20, 20, 20, 20)

        plot_title = QLabel("Recovery Trend")
        plot_title.setFont(QFont("Segoe UI", 14, QFont.Weight.DemiBold))
        plot_title.setStyleSheet("color: #f2f6ff;")
        plot_layout.addWidget(plot_title)

        plot_widget = pg.PlotWidget()
        plot_widget.setBackground("#111827")
        plot_widget.showGrid(x=True, y=True)
        plot_widget.setTitle("")
        plot_widget.setLabel("left", "Value")
        plot_widget.setLabel("bottom", "Period")
        plot_widget.setMouseEnabled(x=True, y=False)

        df = pd.DataFrame(
            {
                "Period": [1, 2, 3, 4, 5],
                "Recovery": [12, 18, 15, 24, 29],
            }
        )
        plot_widget.plot(df["Period"].tolist(), df["Recovery"].tolist(), pen="c", symbol="o", symbolBrush="c")

        plot_layout.addWidget(plot_widget)
        page_layout.addWidget(plot_container)
        return page

    def _apply_theme(self) -> None:
        style_path = Path(__file__).resolve().parents[1] / "resources" / "styles" / "dark.qss"
        if style_path.exists():
            with style_path.open("r", encoding="utf-8") as handle:
                self.setStyleSheet(handle.read())
