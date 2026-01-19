#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主程序测试用例
"""

import pytest
import sys
from pathlib import Path

# 添加src目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from main import main


def test_main_function():
    """测试主函数"""
    result = main()
    assert result == 0


def test_main_import():
    """测试主模块导入"""
    import main
    assert hasattr(main, 'main')
    assert callable(main.main)
