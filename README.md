# Mili - world.execute(me); ｜ 非官方 MV · Unofficial MV

[中文](#中文) · [English](#english) · [Mili — world.execute(me);](https://www.youtube.com/watch?v=ESx_hy1n7HA)

![V4 · 从开场到片尾的25 个关键画面 / 25 key frames from the V4 music video](docs/preview.jpg)

**Python + Skia** · 1920 × 1080 · 60 fps · 03:32.35

## 中文

这是 Mili《world.execute(me);》的非官方 MV 项目，使用 Python 和 Skia 逐帧绘制。仓库提供四个版本的源码，建议先从 V4 开始。

| 版本 | 从哪里读起 |
| --- | --- |
| [V1 · 动态歌词](src/v1/) | [最初的逐帧绘制](src/v1/film.py) |
| [V2 · 连续转场](src/v2/) | [镜头之间的形变](src/v2/camera.py) |
| [V3 · 空间与节奏](src/v3/) | [从频谱提取音乐线索](src/v3/score.py) |
| [V4 · 最新版](src/v4/) | [侧脸、波形与同步脉搏](src/v4/interlude.py) |

### 快速开始

**本仓库包含四版源码和一张预览图，不含音乐、成片或字体。** 请自行准备有权使用的完整原曲（212.35 秒），将 FLAC 文件命名为 `music.flac`，放在 `requirements.txt` 旁。请保留原曲开头的静音，以免画面错拍。

在 Windows 上安装 Python 3.11 和 FFmpeg（含 FFprobe），从项目根目录打开 PowerShell。脚本读取 Windows 系统字体，缺少字体时可调整 [字体映射](src/v4/drawing.py)。

```powershell
python -m pip install --target .renderlib -r requirements.txt
python src/v4/make.py sheet 1.21 4.50 16.25 22.50 31.50 41.70 48.77 52.15 61.60 70.50 74.50 78.97 82.77 86.12 88.50 97.23 106.04 120.30 127.50 136.60 151.50 160.50 172.50 181.50 189.13 --width 384 --cols 5 --name preview
```

打开 `work/v4/preview.jpg` 查看上图对应的 25 帧画面。将命令中的 `v4` 改为 `v1`、`v2` 或 `v3` 即可对比其他版本。

### 导出整片

```powershell
python src/v4/make.py render --cpu --jobs 2
python src/v4/make.py mux
```

默认示例使用 CPU 编码，需要 FFmpeg 支持 `libx264`。使用 NVIDIA NVENC 时去掉 `--cpu`。合成会写入或覆盖 `output/v4/world.execute(me).mp4`。

> 观看提示　00:48 附近有高对比旋转图案，02:27 至 02:57 有快速闪动的文字与图形。

---

## English

This repository contains the source code for four versions of an unofficial music video for Mili’s *world.execute(me);*. Each frame is drawn with Python and Skia. Start with V4 for the latest version.

| Version | Where to start |
| --- | --- |
| [V1 · Kinetic lyrics](src/v1/) | [The original frame renderer](src/v1/film.py) |
| [V2 · Transitions](src/v2/) | [How one shot flows into the next](src/v2/camera.py) |
| [V3 · Depth and rhythm](src/v3/) | [Musical cues from the spectrum](src/v3/score.py) |
| [V4 · Latest](src/v4/) | [Profiles, waveforms and paired pulses](src/v4/interlude.py) |

### Quick start

**This repository includes four versions of the source code and one preview image. Music, rendered videos and fonts are excluded.** Supply a FLAC copy of the full track (212.35 seconds) that you have permission to use. Save it as `music.flac` next to `requirements.txt`. Keep the original leading silence for accurate timing.

Install Python 3.11 and FFmpeg (including FFprobe) on Windows. Open PowerShell in the project root. The renderer uses Windows fonts. If needed, adjust the [font mapping](src/v4/drawing.py).

```powershell
python -m pip install --target .renderlib -r requirements.txt
python src/v4/make.py sheet 1.21 4.50 16.25 22.50 31.50 41.70 48.77 52.15 61.60 70.50 74.50 78.97 82.77 86.12 88.50 97.23 106.04 120.30 127.50 136.60 151.50 160.50 172.50 181.50 189.13 --width 384 --cols 5 --name preview
```

Open `work/v4/preview.jpg` to see the 25 frames shown above. Replace `v4` with `v1`, `v2` or `v3` to compare versions.

### Render the full video

```powershell
python src/v4/make.py render --cpu --jobs 2
python src/v4/make.py mux
```

CPU encoding requires FFmpeg with `libx264`. Omit `--cpu` to use NVIDIA NVENC. The final command writes or replaces `output/v4/world.execute(me).mp4`.

> Viewing note · High-contrast spinning patterns appear around 00:48. Text and graphics flash rapidly from 02:27 to 02:57.
