<p align="center"><img src="docs/media/logo.png" alt="ExamPilot" width="88"></p>
<h1 align="center">ExamPilot</h1>

[English](README_EN.md) · [使用规则](skills/exampilot/SKILL.md) · [更新记录](CHANGELOG.md)

**v0.2.1 · 只在聊天里复习。** 上传课件，告诉 AI 考什么。从第一节到最后一轮速背，你可以随时追问、整组作答，再说一句“继续”。

> **随时追问。** 讲到公式时，直接说“这一步怎么来的？”可以连续追问，也可以回看之前的页。说“继续”后，从原来停下的步骤往下讲。答题中问“B 为什么不行？”不会被当成提交答案。

## 开始一门课

在支持技能安装的 Codex 中安装前先检查源码。

```text
$skill-installer install https://github.com/gowasu0112/ExamPilot/tree/main/skills/exampilot
```

也可以把整个 `skills/exampilot` 放到项目的 `.agents/skills/` 下。添加课件后试试这样说。

> 使用 $exampilot 复习这门课。闭卷，第 3 页不考。按课件顺序一次讲完一节，先讲后测，只出客观题。

| 你发的消息 | 助手如何接着学 |
| --- | --- |
| “第二个概念没听懂” | 解释后回到原来的位置，保留待答题 |
| “B AC 对 D 错” | 整组批改。全对只报分，有错只讲错题 |
| “老师说这节不考” | 跳过对应内容，取消冲突题目 |
| “明天就考了” | 快速过一遍范围，再回到老师和笔记标出的重点 |
| “只给我背诵关键词” | 在聊天中列得分点，按需展开 |

### 能力边界

- 无需额外模型密钥，使用当前 AI 的额度。无需打开网页或导出学习进度。续学依赖对话可见内容，新会话可能需要补充断点。
- 讲解和练习由模型生成。教师要求优先，推测单独标注。请核对关键公式和考试范围。
- 可选的原页索引需要 Python 3.10+ 和 PyMuPDF。PPT/PPTX 转换还需 LibreOffice。把课件放在私有目录，注意宿主的文件与隐私设置。
- 旧版 HTML 示例和编译工具保留用于回归测试。纯对话流程不调用它们。

[参与改进](CONTRIBUTING.md)
