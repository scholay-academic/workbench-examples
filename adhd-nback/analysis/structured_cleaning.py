"""Structured cleaning for the ADHD n-back article, analysis plan v0.5 section 2. Pure standard library; rows are flagged, never altered.

Exclusion order (each child gets the first reason that applies):
 1 unverifiable source: June batch (IDs 1-19), no raw files or answer keys, earlier program version likely
 2 identity mismatch: task-recorded grade or sex differs from the roster (author's decision 2026-12-04)
 3 outside common grade range: grade 6 (no ADHD-symptom child left in grade 6; decision 2026-12-04)
 4 no discrimination: hit rate <= false-alarm rate, first n trials of each block left out
Condition code: n (1/2) | set size (1 = 9 pictures, 2 = 18) | fixation list (1 = cross = no interference, 2 = arrows).
Sex code in task records: 1 = boy, 0 = girl.
"""
import csv, json, os, collections, statistics as st

os.makedirs('outputs', exist_ok=True)
def load(p):
    with open(p, encoding='utf-8') as f:
        return list(csv.DictReader(f))
rows = load('inputs/data/nback_trials_july.csv') + load('inputs/data/nback_trials_june.csv')
roster = {r['id']: r for r in load('inputs/data/participants_roster.csv')}
checks = []
by = collections.defaultdict(list)
for r in rows:
    by[r['id']].append(r)
struct_bad = [pid for pid, t in by.items()
              if len({r['batch'] for r in t}) != 1 or sorted(collections.Counter(r['condition'] for r in t).values()) != [20] * 8]
checks.append(('one batch of 8 conditions x 20 trials per child', len(by), struct_bad))
inc = sum(1 for r in rows if r['answer'] and r['key'] and ((r['answer'] == r['key']) != (r['correct'] == '1')))
checks.append(('correct == (key == answer)', sum(1 for r in rows if r['answer'] and r['key']), inc))

def mode(vals):
    vals = [v for v in vals if v != '']
    return collections.Counter(vals).most_common(1)[0][0] if vals else ''
parts = []
for pid, t in sorted(by.items(), key=lambda kv: int(kv[0])):
    ro = roster.get(pid, {})
    grade = mode([r['grade_recorded'] or r['grade_july'] for r in t])
    sex = {'1': 'M', '0': 'F'}.get(mode([r['sex_code_recorded'] or r['sex_code_july'] for r in t]), '')
    mismatch = [k for k, a, b in (('grade', grade, ro.get('grade_roster')), ('sex', sex, ro.get('sex_roster')), ('group', t[0]['group'], ro.get('group'))) if a != b]
    source = 'june_table' if t[0]['src_june_row'] else ('raw_psychopy' if all(r['src_rar_run'] for r in t) else 'july_recovery_table')
    has_ans = all(r['answer'] for r in t)
    h = [0, 0]; fa = [0, 0]
    if has_ans:
        for r in t:
            if int(r['trial']) <= int(r['condition'][0]): continue
            said = r['key'] == 'f'
            if r['answer'] == 'f': h[0] += said; h[1] += 1
            else: fa[0] += said; fa[1] += 1
    hr = h[0] / h[1] if h[1] else None; far = fa[0] / fa[1] if fa[1] else None
    rts = [float(r['rt_s']) for r in t]
    reasons = []
    if source == 'june_table': reasons.append('unverifiable_source')
    if mismatch: reasons.append('identity_mismatch:' + '+'.join(mismatch))
    if grade == '6': reasons.append('grade_6')
    if has_ans and hr <= far: reasons.append('no_discrimination')
    parts.append(dict(
        id=pid, group=t[0]['group'], grade=grade, sex=sex, grade_band=ro.get('grade_band', ''),
        roster_grade=ro.get('grade_roster', ''), roster_sex=ro.get('sex_roster', ''),
        source=source, has_answers=int(has_ans),
        hit_rate='' if hr is None else round(hr, 4), fa_rate='' if far is None else round(far, 4),
        accuracy=round(sum(r['correct'] == '1' for r in t) / len(t), 4),
        n_rt_below_0_2=sum(x < 0.2 for x in rts), n_rt_above_10=sum(x > 10 for x in rts),
        ars_inattention_mean=ro.get('ars_inattention_mean', ''), ars_hyperactivity_mean=ro.get('ars_hyperactivity_mean', ''),
        ars_total_mean=ro.get('ars_total_mean', ''), ars_level=ro.get('ars_level', ''),
        ars_high_symptom_count=ro.get('ars_high_symptom_count', ''),
        first_exclusion=reasons[0] if reasons else '', all_exclusion_reasons=';'.join(reasons),
        in_main_sample=int(not reasons),
    ))
with open('outputs/participants.csv', 'w', encoding='utf-8', newline='') as g:
    w = csv.DictWriter(g, fieldnames=list(parts[0].keys()), lineterminator='\n'); w.writeheader(); w.writerows(parts)

main = {p['id'] for p in parts if p['in_main_sample']}
pinfo = {p['id']: p for p in parts}
cols = ['id', 'group', 'grade', 'sex', 'in_main_sample', 'n_back', 'set_size', 'interference', 'block_condition',
        'trial_in_block', 'first_n', 'rhythm_position', 'target', 'said_same', 'correct', 'rt_s', 'rt_valid']
with open('outputs/trials_clean.csv', 'w', encoding='utf-8', newline='') as g:
    w = csv.writer(g, lineterminator='\n'); w.writerow(cols)
    for r in sorted(rows, key=lambda r: (int(r['id']), r['condition'], int(r['trial']))):
        c = r['condition']; n = int(c[0]); k = int(r['trial']); p = pinfo[r['id']]
        rt = float(r['rt_s']); corr = r['correct'] == '1'
        w.writerow([r['id'], p['group'], p['grade'], p['sex'], int(r['id'] in main), n, 9 if c[1] == '1' else 18,
                    int(c[2] == '2'), c, k, int(k <= n), int(n == 2 and k % 3 == 0),
                    '' if not r['answer'] else int(r['answer'] == 'f'), '' if not r['key'] else int(r['key'] == 'f'),
                    int(corr), r['rt_s'], int(corr and 0.2 <= rt <= 10)])

def cnt(sel):
    c = collections.Counter((p['group'], p['sex']) for p in sel)
    return dict(total=len(sel), con=c[('con', 'F')] + c[('con', 'M')], exp=c[('exp', 'F')] + c[('exp', 'M')],
                con_F=c[('con', 'F')], con_M=c[('con', 'M')], exp_F=c[('exp', 'F')], exp_M=c[('exp', 'M')])
steps = ['unverifiable_source', 'identity_mismatch', 'grade_6', 'no_discrimination']
flow = {'step0_complete_8x20_records': cnt(parts)}
left = parts
for i, s in enumerate(steps, 1):
    gone = [p for p in left if p['first_exclusion'].startswith(s)]
    left = [p for p in left if not p['first_exclusion'].startswith(s)]
    flow[f'step{i}_remove_{s}'] = {'removed': [(p['id'], p['group'], p['grade'], p['sex']) for p in gone], 'removed_count': cnt(gone), 'remaining': cnt(left)}
assert {p['id'] for p in left} == main
s3 = left
flow['main_sample_by_grade'] = dict(sorted(collections.Counter(f"{p['group']}_g{p['grade']}" for p in s3).items()))
flow['main_sample_by_grade_band'] = dict(sorted(collections.Counter(f"{p['group']}_{p['grade_band']}" for p in s3).items()))
flow['main_sample_by_source'] = dict(sorted(collections.Counter(f"{p['group']}_{p['source']}" for p in s3).items()))
flow['main_sample_ars_level_exp'] = dict(collections.Counter(p['ars_level'] for p in s3 if p['group'] == 'exp'))
flow['main_sample_high_symptom_count_exp'] = dict(sorted(collections.Counter(int(p['ars_high_symptom_count']) for p in s3 if p['group'] == 'exp').items()))
with open('outputs/sample_flow.json', 'w', encoding='utf-8') as g:
    json.dump(flow, g, ensure_ascii=False, indent=1)

mt = [r for r in rows if r['id'] in main]
rts = [float(r['rt_s']) for r in mt]
blk = collections.defaultdict(int)
for r in mt:
    blk[(r['id'], r['condition'])] += (r['answer'] == 'f')
tg = collections.defaultdict(list)
for (pid, c), v in blk.items():
    tg[c].append(v)
summary = dict(main_sample_trials=len(mt), correct_trials=sum(r['correct'] == '1' for r in mt),
               correct_rt_valid_0_2_to_10=sum(r['correct'] == '1' and 0.2 <= float(r['rt_s']) <= 10 for r in mt),
               rt_below_0_2=sum(x < 0.2 for x in rts), rt_above_10=sum(x > 10 for x in rts),
               targets_per_block_mean=dict((c, round(st.mean(v), 2)) for c, v in sorted(tg.items())))
with open('outputs/checks.md', 'w', encoding='utf-8') as g:
    g.write('# Cleaning checks (plan v0.5)\n\n')
    for name, n, res in checks:
        g.write(f'- {name}: {n}; failures: {res}\n')
    g.write('\n## Main-sample trial summary\n\n```\n' + json.dumps(summary, indent=1) + '\n```\n')
print(json.dumps({'checks': [(c[0], c[2]) for c in checks], 'flow': flow, 'summary': summary}, ensure_ascii=False, indent=1))
