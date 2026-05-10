#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
PDF-Word Converter Pro
Портативное приложение для конвертации между PDF и Word документами
"""

import sys
import os

# Добавляем текущую директорию в path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import main

if __name__ == "__main__":
    main()
