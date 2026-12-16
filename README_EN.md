<p align="center"><img src="docs/media/logo.png" alt="ExamPilot" width="92"></p>
<h1 align="center">ExamPilot</h1>
<p align="center"><strong>From your first slide to your last review card.</strong></p>
<p align="center"><a href="https://github.com/gowasu0112/ExamPilot/raw/refs/heads/main/examples/ExamPilot-demo.html">Download demo</a> · <a href="#install">Install</a> · <a href="README.md">简体中文</a></p>

ExamPilot helps you study one section at a time. Check each explanation against the source, practice with immediate feedback and pick up where you stopped.

![Illustrated walkthrough of the econometrics demo](docs/media/tour.gif)

<sub>Illustrated from the demo’s interaction states · Still views of [source review](docs/media/study.png) and [answer feedback](docs/media/quiz.png)</sub>

## Try it

[Download the standalone HTML](https://github.com/gowasu0112/ExamPilot/raw/refs/heads/main/examples/ExamPilot-demo.html) and open it in a browser. No sign-in required. The sample lesson and interface are in Chinese. Mark a page as checked, try three questions and expand a recall card.

Export progress before changing browsers. Import it into the same lesson version or send it to your agent to resume. There is no automatic chat sync.

**v0.1 · Free prototype** · Your agent creates the lessons using its existing allowance. No additional model key is required. Generated lessons work offline.

## Install

Review the files first. In Codex with the installer available, use

```text
$skill-installer install https://github.com/gowasu0112/ExamPilot/tree/main/skills/exampilot
```

Alternatively, copy the entire skills/exampilot directory into .agents/skills/ in your project. Ask the agent to use $exampilot to review the first section of your slides, exclude page 3, and provide clickable questions.

Use Python 3.10+ and PyMuPDF for PDFs. Install LibreOffice on PATH for PPT/PPTX conversion. For setup commands and the lesson schema see [the guide](README.md) and [demo.json](skills/exampilot/scripts/demo.json).

The checks catch page and keyword conflicts, not every semantic error. Verify formulas, converted slides and answer keys. Generated pages embed source images and answers. Keep course materials, output pages and progress private. Files given to your AI may be processed by that provider.

[Skill instructions](skills/exampilot/SKILL.md) · [Contributing](CONTRIBUTING.md)
