
# Snake Game

基于 Python 标准库 tkinter 的经典贪吃蛇游戏，无需安装第三方依赖。

## 项目结构

```
snake_game/
├── main.py          # 程序入口
├── config.py        # 游戏配置（窗口、颜色、帧率等）
├── snake.py         # 蛇的移动与碰撞逻辑
├── food.py          # 食物生成与绘制
├── game.py          # 游戏主循环与状态管理
├── requirements.txt # 无第三方依赖（空文件）
└── README.md
```

## 环境要求

- Python 3.8+
- tkinter（Python 自带，Windows / macOS 通常已包含）

> Linux 若缺少 tkinter，可安装：`sudo apt install python3-tk`

## 运行

```bash
cd D:\Projects\snake_game
python main.py
```

## 操作说明

| 按键 | 功能 |
|------|------|
| ↑ ↓ ← → | 控制方向 |
| W A S D | 控制方向（备用） |
| SPACE / ENTER | 游戏结束后重新开始 |
| ESC | 退出游戏 |

## 游戏规则

- 控制蛇吃红色食物，每吃一个得 1 分
- 蛇身会变长
- 撞到自己身体则游戏结束
- 蛇从屏幕边缘穿出后会从对侧出现（穿墙模式）

## 自定义配置

可在 `config.py` 中修改窗口大小、网格尺寸、帧率和颜色等参数。

# snake_game

