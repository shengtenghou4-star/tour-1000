# Tour 1000 · 千城路线实验室

Improve and verify a tour through 1,000 cities.

**[Try online · 在线体验](https://huggingface.co/spaces/shengtenghou4/tour-1000)** · [Download · 离线包](https://github.com/shengtenghou4-star/tour-1000/releases/download/v1.0.0-rc.2/tour-1000-v1.0.0-rc.2.zip) · [Feedback](https://github.com/shengtenghou4-star/tour-1000/issues)

在同一张千城地图上比较最近邻与参考路线，验证自己的闭合路线。

![Tour 1000](preview.jpg)

## 快速开始

解压后用近期桌面版 Edge 或 Chrome 打开 `index.html`，可离线使用。

点地图或拖动进度条查看局部路线。选择最近邻后，每点一次 2-opt 尝试一次最佳反转。导入应为从 0 开始的 0–999 排列，不重复末尾起点。导出 TXT 后可用 `python verify.py 文件名` 复算。

## 适用范围

点 i 的坐标为 ((73i+19i²) mod 1009, (91i+37i²) mod 1013)。参考闭环长度为 23754.504708，原始多轮搜索记录约 11 分钟，超过当时的 10 分钟时限，未证明全局最优。`python tsp2.py 1 1` 从参考解继续搜索，写入 candidate.txt。验证器第二列为最近邻长度除以当前长度再乘 100。

## 数据与统计

主界面可选简体中文、繁體中文、English、日本語、한국어、Español、Français、Deutsch、Português、Русский 和 العربية。浏览器会记住语言选择。

使用统计默认关闭。开启后仅在当前浏览器按 UTC 日汇总近 30 天的打开、主要操作和业务导出次数。开启当次计为一次打开。统计导出的 JSON 只有产品标识、格式版本和三个合计数。停用会清除统计。页面不上传输入或计数。清理浏览器数据、限制本地存储或更改文件路径可能使统计不可用。

## Quick start

Compare nearest-neighbour and reference routes. Click the map to inspect segments. Apply one 2-opt step at a time. Verify a whitespace-separated permutation starting at 0 using `python verify.py tour.txt`. The reference exceeded the original time budget and has no optimality proof.

Open `index.html` offline in a recent desktop browser. Optional usage counts stay in local storage. Disable to erase them. Usage export contains aggregate counts only.

## Rebuild

Run `python build.py` with Python 3.10+ in this directory. The standard library is sufficient. Edit `ui.js`, `style.css` and `locale.txt` in the source folder before rebuilding. The HTML includes all runtime resources.


## License · 许可

[MIT](LICENSE) · v1.0.0-rc.2
