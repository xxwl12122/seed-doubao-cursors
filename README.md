<div align="center">

**简体中文** | [English](README.en.md)

# 🫧 Seed Doubao Cursors

**豆包 Seed 娘 Windows 11 / 10 全 17 状态双配色 4K 高分屏鼠标指针套装**

*Sky Cyan & Neon Violet · 108 Verified Files · 32–128px HiDPI*

<br/>

[![在线试玩 Live Playground](https://img.shields.io/badge/🎮_在线试玩_Live_Playground-3888ff?style=for-the-badge)](https://xxwl12122.github.io/seed-doubao-cursors/)&nbsp;&nbsp;[![下载最新版本 v1.2.1](https://img.shields.io/badge/⬇_下载_v1.2.1_ZIP-6848dc?style=for-the-badge)](https://github.com/xxwl12122/seed-doubao-cursors/releases/latest)

<br/>

![Windows 11](https://img.shields.io/badge/Windows-11%20%2F%2010-0078D4?style=flat-square&logo=windows)
![4K HiDPI](https://img.shields.io/badge/HiDPI-32~128px%204K-3888ff?style=flat-square)
![Themes](https://img.shields.io/badge/Themes-Sky%20Cyan%20%26%20Neon%20Violet-6848dc?style=flat-square)
![Verified](https://img.shields.io/badge/Verified%20Files-108%20%282%20Themes%20×%203%20Sizes%29-4a8fd8?style=flat-square)
![CI](https://github.com/xxwl12122/seed-doubao-cursors/actions/workflows/ci.yml/badge.svg)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-555555?style=flat-square)](./LICENSE)

<br/>

<!-- AI-CHAN-FAMILY-BANNER-START -->
### 🌟 AI 娘鼠标指针 18 套全家桶合集（15 角色 + 3 限定皮肤）
> 本仓库为 **18 套 AI 娘 4K 鼠标指针全家桶（共 1,944 枚）** 之一 · 点击下方导航表或 [GitHub 主页](https://github.com/xxwl12122) 浏览其余 17 套

![AI 娘鼠标指针 18 套全家桶合集](docs/family.png)
<!-- AI-CHAN-FAMILY-BANNER-END -->

<br/>

### 🫧 晴空青紫（Sky Cyan · 经典默认）
![晴空青紫 17 全状态总览](docs/preview_sheet.png)

### 💜 星夜紫霓（Neon Violet · 副配色）
![星夜紫霓 17 全状态总览](docs/preview_sheet_violet.png)

</div>

---

## 🌟 核心亮点

- **🎨 双配色主题自由切换**：
  - **晴空青紫 (`cursors/`)**：晴空青蓝渐变 + 豆包圆环 + 四芒星芒；
  - **星夜紫霓 (`cursors_violet/`)**：星夜深紫 + 电光青环 + 高对比白光晕。
- **🎮 在线试玩页**：[GitHub Pages 试玩页](https://xxwl12122.github.io/seed-doubao-cursors/)支持深浅背景切换、双配色切换、三套尺寸同屏对比、可涂鸦魔法钢笔，以及每枚指针一键复制 CSS `cursor` 代码。
- **🖥️ 4K 超清多分辨率**：静态 `.cur` 内置 `32 / 48 / 64 / 96 / 128px` 五档位图，动态 `.ani` 内置 `32 / 48 / 64 / 96px` 四档位图。
- **📏 三套尺寸 × 双配色（共 108 个已校验文件）**：迷你 `0.68`、标准 `0.78`（推荐）、萌系大号 `0.95`，全部通过 GitHub Actions CI 与 Windows `LoadCursorFromFileW` / `GetIconInfo` 校验。
- **✨ 可选「轻呼吸动态主指针」**：`01_normal_breathe.ani`（自定义 RIFF `rate` 块），平时稳静不晃眼，每 ~2.8 秒豆包青蓝圆环与星芒轻轻呼吸。
- **🛡️ 安全原子安装 + 自动备份 + 彻底卸载**：安装前两阶段预检全部 17 个文件，首次安装自动备份原有方案，`Restore_Default.bat` 支持一键还原或完全卸载清理。

---

## 🎬 动态指针预览（`.ani`）

<div align="center">

| 呼吸常规彩蛋 (`01_normal_breathe.ani`) | 后台运行 (`03_working.ani`) | 忙 / 加载中 (`04_busy.ani`) | 链接选择 (`15_link.ani`) |
| :---: | :---: | :---: | :---: |
| <img src="docs/demo_normal_breathe.gif" width="136" alt="Breathing normal cursor"/> | <img src="docs/demo_working.gif" width="136" alt="Working animated cursor"/> | <img src="docs/demo_busy.gif" width="136" alt="Busy animated cursor"/> | <img src="docs/demo_link.gif" width="136" alt="Link animated cursor"/> |
| 8 帧（自定义 `rate`） | 12 帧 / 15 fps | 16 帧 / 15 fps | 10 帧 / 12 fps |

</div>

---

## 🚀 快速安装

### 方式一：双击安装（推荐，免管理员权限）

1. 前往 [**Releases**](https://github.com/xxwl12122/seed-doubao-cursors/releases/latest) 下载 `Seed-Doubao-Cursors-v1.2.1.zip` 并**完整解压**（附 `SHA256SUMS.txt`）。
2. 双击 **`Install.bat`**，按中文向导选择配色、尺寸与主指针样式，**即时生效**。

> 🔒 **安全提示**：首次双击网上下载的 `.bat` 可能会弹出 Windows SmartScreen 拦截，点击「**更多信息 → 仍要运行**」即可。

### 方式二：PowerShell 命令行安装

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\Install_Seed_Cursors.ps1 -Theme Cyan -Size Standard -AnimatedNormal -NoPrompt
```

### 方式三：传统 INF 安装（晴空青紫标准版）

右键 [`Install.inf`](./Install.inf) → **安装**，随后在 `控制面板 → 鼠标 → 指针` 中选择 **`Seed Doubao Cursors`**。

### ↩️ 恢复原方案 / 完全卸载

双击 **`Restore_Default.bat`**，或执行：

```powershell
.\Restore_Default_Cursors.ps1 -CleanUninstall -NoPrompt
```

---

## 🛠️ 重新构建与校验

```powershell
pip install -r build/requirements.txt
python build/generate_cursors.py --preset all
python build/export_size_demos.py
python build/make_preview.py --theme cyan
python build/make_preview.py --theme violet
python build/verify_cursors.py
```

---

## 📄 素材出处、致谢与授权（CC BY-NC-SA 4.0）

本项目为**非商业二次创作**，相关素材出处与权利归属如下：

- **原始角色形象与立绘原作者**：[ZipZipPipe（胖次狐）](https://space.bilibili.com/4168597)
- **参考设定图集出处（豆包 Seed 娘 · 横版完整设定图）**：[lmy414/ai-chan-sheets](https://github.com/lmy414/ai-chan-sheets)（补全部分采用 **CC BY-NC-SA 4.0** 协议）

本仓库所有成品指针、脚本、网页试玩页、预览图与文档同样遵循 **[CC BY-NC-SA 4.0](./LICENSE)** 协议：禁止商业用途；转载或二次修改须保留署名并以相同协议共享。如原作者或权利方认为有不妥之处，请提 [Issue](https://github.com/xxwl12122/seed-doubao-cursors/issues) 立即删除。

<!-- AI-CHAN-COLLECTION-START -->
---

## 🌟 AI 娘指针 18 套全家桶导航（15 角色 + 3 限定皮肤）

> 全系列 18 套均适配 **Windows 11 / 10 全 17 状态**、**双配色 × 三尺寸（每套 108 个已校验 4K `.cur`/`.ani`，共 1,944 枚）** 与 **GitHub Pages 在线试玩**；各套原始立绘作者与授权状态单独标注，详情见各仓库 `LICENSE`。

| 角色 / 皮肤与主题 | 双配色方案 | 原设作者 | 仓库地址 | 在线试玩 | 下载 Release |
| :--- | :--- | :---: | :---: | :---: | :---: |
| 🐱 Gemini 娘 · 四角星猫耳 | 深蓝星穹 / 粉白樱星 | ZipZipPipe | [GitHub](https://github.com/xxwl12122/gemini-neko-cursors) | [在线试玩](https://xxwl12122.github.io/gemini-neko-cursors/) | [下载 ZIP](https://github.com/xxwl12122/gemini-neko-cursors/releases/latest) |
| 🐳 DeepSeek 娘 · 鲸鱼女仆 | 深海鲸蓝 / 浪花白蓝 | ZipZipPipe | [GitHub](https://github.com/xxwl12122/deepseek-whale-cursors) | [在线试玩](https://xxwl12122.github.io/deepseek-whale-cursors/) | [下载 ZIP](https://github.com/xxwl12122/deepseek-whale-cursors/releases/latest) |
| 🦇 Grok 娘 · 哥特吸血鬼 | 黑金哥特 / 绯红月影 | ZipZipPipe | [GitHub](https://github.com/xxwl12122/grok-xai-cursors) | [在线试玩](https://xxwl12122.github.io/grok-xai-cursors/) | [下载 ZIP](https://github.com/xxwl12122/grok-xai-cursors/releases/latest) |
| 🐉 GPT 娘 · 白龙娘 | 圣白龙晶 / 星雾紫晶 | ZipZipPipe | [GitHub](https://github.com/xxwl12122/gpt-dragon-cursors) | [在线试玩](https://xxwl12122.github.io/gpt-dragon-cursors/) | [下载 ZIP](https://github.com/xxwl12122/gpt-dragon-cursors/releases/latest) |
| 🌼 Claude 娘 · 橘发与菊花纹 | 暖橘金菊 / 奶杏书卷 | ZipZipPipe | [GitHub](https://github.com/xxwl12122/claude-sunburst-cursors) | [在线试玩](https://xxwl12122.github.io/claude-sunburst-cursors/) | [下载 ZIP](https://github.com/xxwl12122/claude-sunburst-cursors/releases/latest) |
| 🪭 通义千问娘 Qwen · 折扇 | 青花靛紫 / 月白青瓷 | ZipZipPipe | [GitHub](https://github.com/xxwl12122/qwen-fan-cursors) | [在线试玩](https://xxwl12122.github.io/qwen-fan-cursors/) | [下载 ZIP](https://github.com/xxwl12122/qwen-fan-cursors/releases/latest) |
| 🐰 MiMo 兔娘 · 女仆装 | 元气橙白 / 奶白黑结 | @Immyxxr | [GitHub](https://github.com/xxwl12122/mimo-bunny-cursors) | [在线试玩](https://xxwl12122.github.io/mimo-bunny-cursors/) | [下载 ZIP](https://github.com/xxwl12122/mimo-bunny-cursors/releases/latest) |
| **🫧 豆包 Seed 娘 · 圆环星芒** ⭐ 当前仓库 | 晴空青紫 / 星夜紫霓 | ZipZipPipe | [GitHub](https://github.com/xxwl12122/seed-doubao-cursors) | [在线试玩](https://xxwl12122.github.io/seed-doubao-cursors/) | [下载 ZIP](https://github.com/xxwl12122/seed-doubao-cursors/releases/latest) |
| 🌙 Kimi 娘 · 新月三棱镜 | 暗夜月棱 / 银月白纱 | ZipZipPipe | [GitHub](https://github.com/xxwl12122/kimi-moonshot-cursors) | [在线试玩](https://xxwl12122.github.io/kimi-moonshot-cursors/) | [下载 ZIP](https://github.com/xxwl12122/kimi-moonshot-cursors/releases/latest) |
| 🦊 智谱 GLM 娘 · 阔耳狐娘 | 墨狐银徽 / 霜白狐羽 | ZipZipPipe | [GitHub](https://github.com/xxwl12122/glm-fox-cursors) | [在线试玩](https://xxwl12122.github.io/glm-fox-cursors/) | [下载 ZIP](https://github.com/xxwl12122/glm-fox-cursors/releases/latest) |
| 〰️ MiniMax 娘 · 科幻导播 | 莓红声波 / 机能暗黑 | @甶丶 | [GitHub](https://github.com/xxwl12122/minimax-wave-cursors) | [在线试玩](https://xxwl12122.github.io/minimax-wave-cursors/) | [下载 ZIP](https://github.com/xxwl12122/minimax-wave-cursors/releases/latest) |
| 🦉 Muse 娘 · 雪鸮居家形态 | 奶白雪鸮 / 夜鸮灯影 | 未标注 (unknown) | [GitHub](https://github.com/xxwl12122/muse-owl-cursors) | [在线试玩](https://xxwl12122.github.io/muse-owl-cursors/) | [下载 ZIP](https://github.com/xxwl12122/muse-owl-cursors/releases/latest) |
| 🧊 文心一言娘 ERNIE · 蓝光魔方 | 苍蓝魔方 / 晴白蓝带 | ZipZipPipe | [GitHub](https://github.com/xxwl12122/ernie-cube-cursors) | [在线试玩](https://xxwl12122.github.io/ernie-cube-cursors/) | [下载 ZIP](https://github.com/xxwl12122/ernie-cube-cursors/releases/latest) |
| 🐱 LongCat 娘 · 现代外套 | 柠黄电光 / 暗夜霓绿 | @甶丶 | [GitHub](https://github.com/xxwl12122/longcat-neko-cursors) | [在线试玩](https://xxwl12122.github.io/longcat-neko-cursors/) | [下载 ZIP](https://github.com/xxwl12122/longcat-neko-cursors/releases/latest) |
| 🥖 Mistral 娘 · 法棍猫猫 | 炽橙法棍 / 奶油金猫 | ZipZipPipe | [GitHub](https://github.com/xxwl12122/mistral-baguette-cursors) | [在线试玩](https://xxwl12122.github.io/mistral-baguette-cursors/) | [下载 ZIP](https://github.com/xxwl12122/mistral-baguette-cursors/releases/latest) |
| ⚡ MiMo 兔娘 · 机能外套 | 机能橙黑 / 霜白机甲 | @甶丶 | [GitHub](https://github.com/xxwl12122/mimo-techwear-cursors) | [在线试玩](https://xxwl12122.github.io/mimo-techwear-cursors/) | [下载 ZIP](https://github.com/xxwl12122/mimo-techwear-cursors/releases/latest) |
| 🐙 MiniMax 娘 · 章鱼风衣 | 珊瑚章鱼 / 灰蓝暗访 | 未标注 (unknown) | [GitHub](https://github.com/xxwl12122/minimax-octopus-cursors) | [在线试玩](https://xxwl12122.github.io/minimax-octopus-cursors/) | [下载 ZIP](https://github.com/xxwl12122/minimax-octopus-cursors/releases/latest) |
| ❄️ DeepSeek 娘 · 冬装小肥鱼 | 冬夜藏青 / 雪绒冰蓝 | 未标注 (unknown) | [GitHub](https://github.com/xxwl12122/deepseek-winter-cursors) | [在线试玩](https://xxwl12122.github.io/deepseek-winter-cursors/) | [下载 ZIP](https://github.com/xxwl12122/deepseek-winter-cursors/releases/latest) |
<!-- AI-CHAN-COLLECTION-END -->
