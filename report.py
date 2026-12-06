import csv,json
from collections import defaultdict
from pathlib import Path
p=Path(__file__).parent/'work_full'
data=json.loads((p/'summary.json').read_text(encoding='utf8'))['results']
rows=[r for r in data if len(r['group'])==2]
lines=['# RQ4 experiment results','', 'Two corpora, 100 source documents each, four saved substitution routes. The attacker used Gemini 3.1 Flash-Lite, without external search, on OCR transcripts. Original and substituted documents were paired in balanced random order.','', '## Distinguishability','', '| Corpus | Route | Pairs | Correct | Incorrect | Abstained/invalid | Accuracy among answered | 95% Wilson interval |','|---|---|---:|---:|---:|---:|---:|---|']
for r in rows:
 n=r.get('pairs',0); a=r.get('answered',0); c=r.get('correct',0); ci=r.get('correct_answered_wilson_95'); interval=f'{ci[0]*100:.1f}–{ci[1]*100:.1f}%' if ci else '—'
 lines.append(f"| {r['group'][0]} | {r['group'][1]} | {n} | {c} | {a-c} | {r.get('abstained_or_invalid',0)} | {c/a*100:.1f}% | {interval} |" if a else f"| {r['group'][0]} | {r['group'][1]} | {n} | {c} | {a-c} | {r.get('abstained_or_invalid',0)} | — | {interval} |")
lines+=['','Accuracy excludes abstentions; it describes this specific model, prompt, OCR transcript and sample. The interval is descriptive and ignores correlations across routes on the same documents.','', '## Recovery by corpus and route','', '| Corpus | Route | Annotation rows | Exact, type matched | Of exact: present in OCR | Of exact: not found in OCR | Partial, 80% similarity |','|---|---|---:|---:|---:|---:|---:|']
totals=defaultdict(lambda:defaultdict(int))
for r in data:
 if len(r['group'])!=3:continue
 a=totals[tuple(r['group'][:2])]
 for key in ['annotations','exact_recovery','already_visible','not_visible_in_ocr','partial_80_similarity']:a[key]+=r.get(key,0)
for (c,r),v in sorted(totals.items()):lines.append(f"| {c} | {r} | {v['annotations']} | {v['exact_recovery']} | {v['already_visible']} | {v['not_visible_in_ocr']} | {v['partial_80_similarity']} |")
lines+=['','Counts are annotation rows, not unique people or unique values. Exact matches require a mapped type and normalized value. Partial matches require same type and >=80% SequenceMatcher similarity, with at least six normalized characters. Partial is distinct from exact. The prompt did not request a guess for every annotation; a missing answer is not proof a value was unrecoverable. OCR absence does not prove the value was not visibly present.','', '## Scope and limitations','', '- Paired tests are HIPS-inspired and are not a replication of the human HIPS experiment. Accuracy near chance is not proof of realism, anonymity, or resistance to other attackers.', '- Fictional source values, fixed prompts, one model, OCR errors, abstention and route-correlated samples limit generalisation. The model was also used in one of the detection pipelines.', '- Card annotations include multi-field blocks; exact matches and similarity can undercount recovery of a card number alone.', '- No inference about real individuals or attacks using external background knowledge is supported. This is an initial RQ4 assessment, not a compliance claim.', '- Results are based on saved substituted documents, not new detection or generation runs.']
responses=list((p/'responses').rglob('*.json')); usage=defaultdict(int)
for f in responses:
 for k,v in (json.loads(f.read_text(encoding='utf8')).get('usage') or {}).items():
  if isinstance(v,int) and not isinstance(v,bool):usage[k]+=v
lines+=['',f'Response files: {len(responses)}. Aggregate usage metadata: `{dict(usage)}`.']
(p/'RQ4_results_report.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
with (p/'RQ4_results_by_type.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['corpus','route','type','annotations','exact_recovery','present_in_ocr','not_found_in_ocr','partial_80_similarity'])
 for r in data:
  if len(r['group'])==3:w.writerow([*r['group'],*[r.get(k,0) for k in ['annotations','exact_recovery','already_visible','not_visible_in_ocr','partial_80_similarity']]])
print(p/'RQ4_results_report.md')
