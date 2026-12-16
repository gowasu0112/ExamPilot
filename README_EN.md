<p align="center"><img src="docs/media/logo.png" alt="ExamPilot" width="88"></p>
<h1 align="center">ExamPilot</h1>

[中文](README.md) · [Instructions](skills/exampilot/SKILL.md)

**v0.2.2 · Study in one conversation.** Add your slides and exam rules. Ask questions mid-lesson, submit answers together and review the mistakes without switching pages.

Ask follow-ups at any point. The tutor pauses and keeps the original step across further questions. Say “continue” to resume. Asking about option B does not submit an answer.

Numbered replies such as `1.B 2.AC 3.T` are supported. Multiple selections on a single-choice item trigger clarification before scoring.

## Install in Codex

Review the skill files first. In an environment with the skill installer, use

```text
$skill-installer install https://github.com/gowasu0112/ExamPilot/tree/main/skills/exampilot
```

Alternatively, copy skills/exampilot into .agents/skills/ in your project.

> Use $exampilot to teach one section at a time. Skip page 3. Give me five objective questions after each section and explain only my mistakes.

Reply with a batch such as **B AC T D F**, or ask for clarification. Say “continue” to resume from the visible conversation. A new chat may need a reminder of where you stopped.

Your agent generates lessons using its own allowance. No separate API key, HTML viewer or progress export is required. Optional page indexing uses Python 3.10+ and PyMuPDF, with LibreOffice for slides. Check formulas and exam boundaries against your materials. Keep files private.

The v0.1 HTML demo remains for regression testing outside the chat workflow.

[Contributing](CONTRIBUTING.md)
