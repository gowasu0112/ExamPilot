# ExamPilot · Study from your own slides

[简体中文](README.md) · [Try the demo](examples/ExamPilot-demo.html) · [Contributing](CONTRIBUTING.md)

ExamPilot turns course materials into guided lessons, clickable quizzes and recall cards. The host agent writes the content. The local compiler creates a standalone HTML page. No separate model key is required. Your host’s usage limits apply.

## Try it

Download the example HTML and open it in a browser. The sample lesson and interface are in Chinese. Check the source pages, answer three questions, then review the keywords. Export progress before changing browsers. Reimport it on the same version of the lesson, or send it to your agent to resume. There is no automatic chat sync.

## Install

Review the files first. In Codex with the installer available, once the repository is published, use

```text
$skill-installer install https://github.com/gowasu0112/ExamPilot/tree/main/skills/exampilot
```

Alternatively, copy the entire skills/exampilot directory into .agents/skills/ in your project. Ask the agent to use $exampilot to review the first section of your slides, exclude page 3, and provide clickable questions.

Use Python 3.10+ and PyMuPDF for PDFs. Install LibreOffice on PATH for PPT/PPTX conversion. For setup commands and the lesson schema see [the guide](README.md) and [demo.json](skills/exampilot/scripts/demo.json).

The checks catch page and keyword conflicts, not every semantic error. Verify formulas, converted slides and answer keys. Generated pages embed source images and answers. Keep course materials, output pages and progress private. Files given to your AI may be processed by that provider.
