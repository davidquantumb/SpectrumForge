# SpectrumForge

SpectrumForge is a solo-side-project idea for generating vivid, experimentally random personal projects. It mixes web2 and web3 flavors, tooling, AI, and scientific angles so every suggestion feels like a real one-off concept I could build after-hours.

The output is justifications, medium, and a rough roadmap, aiming to mimic how I would jot down a pitch before starting the work. The corpus respects the 50/50 web2/web3 split while keeping tool, script, bot, and tutorial vibes in rotation.

## Goals

- Document a believable solo workflow, including small experiments, notes, and CLI helpers.
- Keep everything English and human in tone to look like my own personal dev diary.
- Never actually execute builds or tests; just write the scaffolding and notes as if they were ready to run.

## Usage

Run the CLI to seed the next solo experiment:

```bash
python -m spectrumforge.cli --seed 42
```

The command prints a JSON summary with a title, flavor, stack, and a short roadmap so I can copy/paste it to a new issue.

## Testing

I jot down what I expect from `tests/test_generator.py` rather than running them. The simple assertions act as reminders that the data structure should stay consistent.

## Workflow Notes

Ideas get grouped into folders, notes, and quick scripts as if every draft was an evening side project. The documentation stays light and human because this is purposefully a one-person habit tracker. I also keep a short `notes/experiment-journal.md` log so I can remember how I phrased the idea on a given night.

## Logbook Helpers

I keep a tiny shell helper under `scripts/record-idea.sh` so I can reprint a seed-based idea quickly and drop it into the logbook or a future issue.

I can also use `format_summary` to turn the idea into markdown before copying it into a journal page—just import `{ generate_project, format_summary }` and print the result.

## Next Steps
Detailed phases live in `docs/roadmap.md` so I can revisit what to work on next without flipping through commits.
I also jot the nights when I finish a chunk inside `notes/reflections.md` so the project feels like a personal diary.
1. Sketch an idea bible that justifies the project directions.
2. Build a generator that mixes categories, mediums, and tech stacks.
3. Commit often with varied timestamps so it shows a genuine progression.
