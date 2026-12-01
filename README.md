# pairwise-window-chrome-fullscreen

## 领域

应用开发

## 主题

自绘标题栏命中与全屏重算

## 说明

命中按系统非客户区、全屏按布局重算、按钮按缩放换算。

## 目录

- `desktop/__init__.py`
- `desktop/chrome.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_chrome.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
