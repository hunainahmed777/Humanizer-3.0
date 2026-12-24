<p align="center">
  <img src="assets/logo.png" width="144" height="144" alt="Humanizer 3.0 logo">
</p>

# Humanizer 3.0

A writing skill for people who want a clearer draft that still sounds like them. Humanizer helps preserve the details that matter, from the limits of a research finding to the way you switch languages in a message.

**Before**

> It is important to note that in our pilot study, a total of 12 out of 15 participants were able to complete the task without assistance.

**After**

> In our pilot, 12 of 15 participants completed the task without help.

The shorter version keeps the sample size, the pilot setting and what counted as success.

## Try it in any chat

Copy this into a chat and add a paragraph of your own.

> Tighten this paragraph. Keep my wording where it already works. Preserve every number, name and qualification. If a claim sounds stronger after the edit, put the original wording back.

That’s a quick way to try the editing style. The full skill also includes [genre examples](skills/humanizer/references/genre-playbook.md) and a local checker.

## Install with the skills CLI

```bash
npx skills add hunainahmed777/Humanizer-3.0 --skill humanizer
```

## Install in Codex

Paste this request into Codex with the skill installer available.

```text
$skill-installer install https://github.com/hunainahmed777/Humanizer-3.0/tree/main/skills/humanizer
```

For manual installation, [download the repository ZIP](https://github.com/hunainahmed777/Humanizer-3.0/archive/refs/heads/main.zip), extract it and copy the entire `skills/humanizer` folder into `~/.agents/skills/`. Check that `~/.agents/skills/humanizer/SKILL.md` exists. Restart Codex if the skill doesn't appear. See the [Codex skills guide](https://developers.openai.com/codex/skills/) for other locations.

## Try it

Paste your draft after one of these prompts.

| Mode | Example request |
| --- | --- |
| Light | `$humanizer Proofread this email. Keep the informal opening.` |
| Natural | `$humanizer Tighten this project update. Keep the technical details and my tone.` |
| Deep | `$humanizer Reorganise this report around the main finding. Keep the limitations next to the results.` |
| Voice match | `$humanizer Use the first message as a style sample. Edit only the second. Keep my mix of Roman Urdu and English.` |
| Audit | `$humanizer Flag any claims that go beyond the results. Show the most important issue first.` |

## Check an edit locally

The optional [Python checker](skills/humanizer/scripts/check_edit.py) uses only the standard library. Run it from the `skills/humanizer` folder with two UTF-8 files.

```bash
python3 scripts/check_edit.py original.txt revised.txt --max-words 250 --keep "42 ms"
```

For interface copy in JSON, restrict changes to a particular field.

```bash
python3 scripts/check_edit.py original.json revised.json --json --edit-field /error
```

The checker reports changes to common patterns such as numbers, citations, links and placeholders. Exit code `0` means the selected checks passed, `1` means there are differences to review, and `2` means the input or command was invalid. The checker runs locally. Review the meaning yourself, since two sentences can contain the same numbers and make different claims.

## Inside the skill

Read the [editing instructions](skills/humanizer/SKILL.md), browse the [genre examples](skills/humanizer/references/genre-playbook.md) or explore the [editorial sources](skills/humanizer/references/editorial-foundations.md).

You can download, install and use Humanizer for your own writing. Follow any disclosure rules that apply to your work.

## When “make it better” could mean a few things

[Readback](https://github.com/hunainahmed777/Readback#try-it-in-any-chat) is my other skill. Ask it to check what you mean before editing. A shorter report and a report that’s easier to skim can be two very different drafts.
