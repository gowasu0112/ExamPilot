<p align="center"><img src="docs/media/logo.png" alt="ExamPilot" width="92"></p>
<h1 align="center">ExamPilot</h1>
<p align="center"><strong>从第一张课件，到考前最后一张速背卡。</strong></p>
<p align="center"><a href="https://github.com/gowasu0112/ExamPilot/raw/refs/heads/main/examples/ExamPilot-demo.html">下载交互示例</a> · <a href="#在-codex-中使用">安装 Skill</a> · <a href="README_EN.md">English</a></p>

把课件和老师划的范围交给 AI。ExamPilot 按章节带你复习，讲解旁边就能核对原页。下次学习时，带上进度文件，从上次停下的地方继续。

![计量经济学示例，从逐页核对到错题反馈和关键词速背](docs/media/tour.gif)

<sub>根据示例程序的交互状态绘制 · 静态图可查看 [逐页学](docs/media/study.png) 和 [错题解析](docs/media/quiz.png)</sub>

## 先试一次

[下载示例 HTML](https://github.com/gowasu0112/ExamPilot/raw/refs/heads/main/examples/ExamPilot-demo.html)，在浏览器打开。无需登录或安装，示例使用自编的计量经济学讲义。

| 逐页学 | 随堂练 | 速背卡 |
| --- | --- | --- |
| 对照原页和讲解，亲自标记已核对的内容。 | 点击完成单选、多选和判断题，查看错因。 | 先看关键词回忆答案，再展开完整要点。 |

**v0.1 · 免费原型**　复习页生成后可以离线打开。制作自己的课程需要支持 Skill 的 AI 工具，消耗该工具的额度，无需额外申请模型密钥。

## 在 Codex 中使用

在支持技能安装的 Codex 环境中输入以下命令。安装前请检查文件内容。

```text
$skill-installer install https://github.com/gowasu0112/ExamPilot/tree/main/skills/exampilot
```

也可手动将整个 `skills/exampilot` 文件夹复制到项目的 `.agents/skills/` 下。确认宿主识别到 exampilot，再添加课件并发送：

> 使用 $exampilot 复习这份讲义。闭卷，第 3 页明确不考，只出可点击的客观题。先带我学完第一节，用原页核对，再做题。全对只报得分。

课件解析使用 Python 3.10+ 和 PyMuPDF（`python -m pip install PyMuPDF`）。直接导入 PPT/PPTX 还需本机 LibreOffice，命令行能找到 soffice 或 libreoffice。也可以事先导出 PDF。

## 它如何工作

1. 本地脚本提取文字和原页截图，以“文件序号.页码”定位。课件转换和扫描件可能遗漏内容，公式、图表应对照原页。
2. 宿主模型依据考试规则编写章节和题目。编译器检查准入页、排除页、禁考词、题型与答案结构。仍需人工核对语义、答案和知识覆盖。
3. 浏览器独立运行复习页。核对进度代表你标记的页数。课件内容和答案会嵌入文件，适合自测。
4. 浏览器会尝试保存进度。换设备请导出 JSON，在同一版练习页导入。想让 AI 接着讲时把记录传回对话。浏览器与 AI 暂无自动同步。

## 开发与验证

在项目根目录执行。示例与测试仅用 Python 标准库。

```bash
python skills/exampilot/scripts/pilot.py demo trial.html
python -m unittest discover -s tests
```

处理真实课件时，在仓库外新建私人目录。以下示例假定已在项目根目录，private 为本地临时目录。

```bash
python skills/exampilot/scripts/pilot.py index private/index.json notes.pdf
# 让宿主按 scripts/demo.json 的格式写 private/lesson.json，页号要对应本次索引
python skills/exampilot/scripts/pilot.py build private/index.json private/lesson.json private/lesson.html
```

每次索引使用新的输出名，避免覆盖已有原页。不要公开课件、私人笔记、进度或含有课程内容的 HTML。若将材料交给云端 AI，数据处理遵循相应宿主的设置。

[更新记录](CHANGELOG.md)

[查看使用规则](skills/exampilot/SKILL.md) · [参与改进](CONTRIBUTING.md)
