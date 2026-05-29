# HeroDuplicateChecker

英雄重复检测工具，用于检查每行 5 个英雄配置中的英雄 ID 是否重复。

## 功能

- 支持粘贴 `队伍ID + 5个英雄`。
- 支持只粘贴 `5个英雄`，结果中会用行号定位。
- 英雄配置格式示例：`2019,3,1,270`。
- 检查时只比较第一个逗号前的英雄 ID。
- 如果发现重复，会输出队伍 ID 或行号、重复英雄 ID、重复位置。

## 使用

直接运行：

```powershell
dist\HeroDuplicateChecker.exe
```

或者使用 Python 运行源码：

```powershell
python hero_duplicate_checker.py
```

## 打包

安装 PyInstaller：

```powershell
python -m pip install pyinstaller
```

重新打包：

```powershell
python -m PyInstaller --onefile --windowed --name HeroDuplicateChecker hero_duplicate_checker.py
```

生成文件位于：

```text
dist\HeroDuplicateChecker.exe
```
