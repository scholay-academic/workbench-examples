# Sample project: an n-back task and ADHD symptoms in school-age children

A real project, published by its author as the sample for Scholay Workbench: a journal article in progress, with its data and one recorded analysis. It is a draft. The chapters carry `[TBD]` marks where a fact is still to be settled, and they are left in on purpose: they show how a manuscript looks while it is being written.

## What is here

| Path | What it is |
| --- | --- |
| `manuscript/manuscript.yaml` | The manuscript: title, language, the order of the chapters; the author's name is left out |
| `manuscript/chapters/` | Six Markdown chapters, abstract to conclusion |
| `data/participants_roster.csv` | 196 children: study id, group, grade, sex, and for the ADHD-symptom group the parent-rated ARS-IV means |
| `data/nback_trials_july.csv` | 21,120 trials of 132 children: condition, trial, correctness, response time, expected and pressed key |
| `data/nback_trials_june.csv` | 3,040 trials of 19 children from an earlier batch; the expected and pressed keys were not kept |
| `analysis/structured_cleaning.py` | The cleaning step as it ran in Scholay's sandbox: standard library only, rows flagged and never altered |

The chapters' comments and `[TBD]` marks speak of "the original report": an earlier, longer write-up of the same study, in which most of the reported values were first given. It and the project's analysis plan are not part of the sample. The values in the results chapter are that report's and have not yet been recomputed from the files here, so a run on these data will not reproduce them exactly.

The column `condition_basis` of the trial files says where a trial's condition code was read from, in the words of the original records: `6月results数字块头` (the numeric block header of the June results file), `7月按键表参数块头` (the parameter block header of the July key table), `RAR参数块头` (the parameter block header of the archived raw files) and `RAR及7月按键表参数块头` (both of the last two, agreeing). The values are kept as they are so that the files stay the ones the analysis ran on.

## Data statement

- **Origin.** The data were collected by the author in a school-based study, at one primary school in northern China. The school, the town and the province are left unnamed here on purpose; the manuscript copy in this folder words the place the same way.
- **Consent and ethics.** Taking part was arranged through the school, which organised the parents' consent. There was no review by an ethics committee, and the author holds no written approval or signed consent forms. Nothing in this folder should be read as saying otherwise, and the manuscript's own statement on ethics is still marked `[TBD]`.
- **What identifies no one.** Children appear under numbers given for the study. The files hold no names, birth dates, classes, addresses or contact details, and the rosters the numbers were assigned from are not published.
- **What remains.** Group, grade and sex are kept, because the analysis uses them. The files are the ones the project's recorded analysis ran on, unchanged; their SHA-256 digests begin `255755b1aadccd17` (roster), `3493094e49c689fe` (July) and `d646c3980c4bfb65` (June).
- **Limits of the data.** The control group has no ARS-IV scores. The June batch has no answer keys, so its trials cannot be scored for sensitivity. Teacher ratings are not included.
- **Use.** The data are here to show the software at work and to let the analysis be run again. They support no clinical judgement about any child. Do not try to work out who a child is, and do not join these files with other data for that purpose.
- **Removal.** A request to take the data down, from a participant's family or from the school, can be made in an issue on this repository without giving personal details in it.

The manuscript, the data and the script are under CC BY 4.0 (see `LICENSE.md` at the top of this repository); the conditions under *Use* above apply whatever the licence. The software has its own licence, in its own repository.

## Trying it

A project folder is made by Scholay, not adopted, so the sample is copied into a new project:

1. In Obsidian, on Scholay's Projects page, make a new project of the kind *paper*.
2. Copy `manuscript/` and `data/` from this folder into the new project's folder. Scholay takes the chapters in as one recorded version the next time the project is at rest.
3. On the Data page, register the three files as datasets.
4. Ask the assistant to run the cleaning step on them, or run `analysis/structured_cleaning.py` yourself from a folder where the three files are under `inputs/data/`.
