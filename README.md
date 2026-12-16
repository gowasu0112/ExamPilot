# ExamPilot · 期末复习搭子

[English](README_EN.md) · [体验示例](examples/ExamPilot-demo.html) · [使用规则](skills/exampilot/SKILL.md) · [参与改进](CONTRIBUTING.md)

把课件交给你常用的 AI，按老师划定的考试范围，带你学完第一节、做完第一组题，再从上次停下的地方继续。

**v0.1 · 免费原型**　支持宿主 Agent 读取的 Skill 和可离线打开的复习页。无需单独申请模型密钥。生成讲解与试题会使用宿主自己的额度。

## 先试一次

打开上方「体验示例」，下载 HTML 文件后用浏览器打开。先在「逐页学」中核对示例讲义，再到「随堂练」点击单选、多选和判断题。答错会显示原因，最后切换到「速背卡」回忆关键词。演示使用自编的计量经济学内容，无需登录。

## 在 Codex 中使用

发布到 main 后，在支持技能安装的 Codex 环境中输入以下命令。安装前请检查文件内容。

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
