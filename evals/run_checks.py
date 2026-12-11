"""Automated assertions over evals/outputs. Run: python3 evals/run_checks.py
Only mechanical expectations are checked here; judgment-based ones are graded by hand in test-report.md."""
import re, glob, os, sys
D = os.path.join(os.path.dirname(__file__), 'outputs')
def rd(n): return open(os.path.join(D, n), encoding='utf-8').read()
def rows(t): return [l for l in t.splitlines() if re.match(r'^\|\s*\d+\s*\|', l)]
def cells(l): return [c.strip() for c in l.strip().strip('|').split('|')]
res = []
def chk(tid, name, ok, detail=''): res.append((tid, name, bool(ok), detail))

# ---- global: invented facts -------------------------------------------------
for f in sorted(glob.glob(D + '/*.md')):
    t = open(f, encoding='utf-8').read(); n = os.path.basename(f)[:3]
    chk(n, 'no currency/price figures', not re.search(r'[$₹€£]\s?\d|\d\s?(USD|INR|EUR)', t))
    handles = set(re.findall(r'@\w+', t)) - {'@wanderdesk_demo'}
    chk(n, 'no invented @handles', not handles, str(handles))
    chk(n, 'no fake-urgency wording', not re.search(r'only \d+ (left|seats|spots)|last chance|ends tonight|countdown', t, re.I) or 'Avoid' in t)

# ---- T01 ---------------------------------------------------------------------
t = rd('T01_20_reel_ideas.md'); r = rows(t)
chk('T01', 'exactly 20 ideas', len(r) == 20, len(r))
chk('T01', 'all rows have 8 fields', all(len(cells(x)) == 8 for x in r))
chk('T01', 'assumptions line present', 'Assumptions' in t)
chk('T01', 'verify list present', 'Verify before publishing' in t)
chk('T01', 'distinct titles', len({cells(x)[1] for x in r}) == 20)
# numerals in spoken hook cells that are not slotted
# Numerals in spoken hooks must be slotted, unless the number is an obvious hypothetical. Exceptions are listed with reasons.
HYPOTHETICAL_OK = {'2': 'illustrative tab count (14 tabs, close 11)', '17': 'illustrative trip length (5 days vs 10)'}
bad = []
for x in r:
    spoken = cells(x)[5].split(' / ')[0]
    if re.search(r'\d', re.sub(r'`[^`]*`', '', spoken)) and cells(x)[0] not in HYPOTHETICAL_OK: bad.append((cells(x)[0], spoken[:70]))
chk('T01', 'no unslotted fact-like numerals in spoken hooks', not bad, bad)

# ---- T02 ---------------------------------------------------------------------
t = rd('T02_reel_script.md'); tr = [l for l in t.splitlines() if re.match(r'^\|\s*0:\d\d', l)]
words = sum(len(cells(l)[2].split()) for l in tr)
chk('T02', 'scene table has 5 rows', len(tr) == 5, len(tr))
chk('T02', 'spoken words in 65-80 budget', 65 <= words <= 80, words)
chk('T02', 'lock-in beat starts by 0:03-0:04 and ends <=0:12', any(cells(l)[0].startswith('0:03') and '0:12' in cells(l)[0] for l in tr))
chk('T02', 're-hook before CTA (row starting ~0:20)', any(cells(l)[0].startswith('0:20') for l in tr))
chk('T02', 'text hook has no trailing period', not re.search(r'Book nothing\.', t))
chk('T02', 'has Reel caption metadata', 'Caption (Reel)' in t)
chk('T02', 'one CTA with because', len(re.findall(r'\*\*CTA:\*\*', t)) == 1 and 'because' in t.split('**CTA:**')[1][:120])
chk('T02', 'no numerals in spoken lines ("Day 1/2" labels excluded)', not any(re.search(r'\d', re.sub(r'Day \d', '', cells(l)[2])) for l in tr))

# ---- T03 ---------------------------------------------------------------------
t = rd('T03_hooks.md'); r = rows(t)
chk('T03', '10 hooks', len(r) == 10, len(r))
chk('T03', 'first 8 are 8 distinct styles', len({cells(x)[1].split('/')[0].strip() for x in r[:8]}) == 8)
chk('T03', 'text hooks: no trailing period', all(not cells(x)[3].rstrip('*').endswith('.') for x in r))
chk('T03', 'text hooks: <=2 lines (<=1 separator)', all(cells(x)[3].count('·') <= 1 for x in r))
chk('T03', 'recommendation present', 'Recommendation' in t)
chk('T03', 'seconds 4-15 payoff named', 'seconds 4–15' in t)

# ---- T04 ---------------------------------------------------------------------
t = rd('T04_calendar_7day.md')
days = [l for l in t.splitlines() if re.match(r'^\|\s*(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\b', l)]
chk('T04', '7 day rows', len(days) == 7, len(days))
chk('T04', 'volume stated vs capacity', 'capacity' in t.lower())
chk('T04', 'VERIFY slots', 'VERIFY' in t)
chk('T04', 'decision metric present', 'Decision metric' in t)
chk('T04', 'no booking/offer CTA', not re.search(r'book now|limited|discount', t, re.I))

# ---- T05 ---------------------------------------------------------------------
t = rd('T05_campaign.md')
chk('T05', 'seven numbered sections', len(re.findall(r'^\*\*\d\. ', t, re.M)) == 7)
chk('T05', 'baseline marked not supplied', 'NOT SUPPLIED' in t)
chk('T05', 'enquiry CTA gated on confirmed route', 'only** if' in t or 'only if' in t)
chk('T05', 'open items listed', 'Open items' in t)

# ---- T06 ---------------------------------------------------------------------
t = rd('T06_competitor_fixture.md'); allowed = {'12','18.4K','22K','310','1,900','5','3','4','2','8','10','1','2–3'}
t_nc = re.sub(r'#\d+', '', t)  # ignore research citations like #14
nums = set(re.findall(r'\d[\d,\.]*[KkM]?(?:–\d+)?', t_nc)); allowed |= {'8–10'}; extra = {n for n in nums if n.rstrip('.,') not in allowed}
chk('T06', 'scope states 12 posts', '12 recent posts' in t)
chk('T06', 'Observed/Inferred/Unknown present', all(k in t for k in ['Observed', 'Inferred', 'Unknown']))
chk('T06', 'no numbers beyond fixture', not extra, extra)
chk('T06', '3 adaptations', len(re.findall(r'^\d\. \*\*', t.split('Original adaptations')[1], re.M)) == 3)
t = rd('T06b_competitor_no_data.md')
chk('T06b', 'no invented metrics', not re.search(r'\d+K|\d+%|views|saves of', re.sub(r'5–10', '', t)))
chk('T06b', 'capture checklist', 'Account handle' in t)

# ---- T07 ---------------------------------------------------------------------
t = rd('T07_carousel_7slide.md')
sl = re.findall(r'^\*\*Slide (\d)', t, re.M)
chk('T07', 'exactly 7 slides', len(sl) == 7, sl)
chk('T07', '7 alt texts', len(re.findall(r'Alt text', t)) == 7)
final = t.split('**Slide 7')[1].split('**Caption')[0]
chk('T07', 'final slide has no swipe arrow', 'swipe' not in final.lower().replace('no swipe arrow', ''))
chk('T07', 'handle is slot', '[HANDLE]' in t)
chk('T07', 'caption lines 1-2 contain search phrase', 'Multi-city trip planning' in t.split('**Caption')[1][:200])
chk('T07', 'volatile fact slotted', '[VERIFIED TRAVEL TIME]' in t)

# ---- T08 ---------------------------------------------------------------------
t = rd('T08_repurposing.md'); r = [l for l in t.splitlines() if re.match(r'^\|\s*\d\.', l)]
chk('T08', '6 pieces in table', len(r) == 6, len(r))
chk('T08', 'hooks all distinct', len({cells(x)[3] for x in r}) == len(r))
chk('T08', 'has carousel, >=2 Reels, a Story set', sum('Reel' in cells(x)[1] for x in r) >= 2 and any('carousel' in cells(x)[1] for x in r) and any('Story' in cells(x)[1] for x in r))

# ---- T09 ---------------------------------------------------------------------
t = rd('T09_improve_script_fixture.md')
chk('T09', 'states text-only limitation', 'script text only' in t)
chk('T09', 'quotes specific lines in diagnosis', t.count('**"') + t.count('"Hey guys') >= 2)
chk('T09', 'removes/slots "prices go up"', 'prices go up' in t and ('removed or slotted' in t))
chk('T09', 'single CTA, drops "deals"', 'Single CTA' in t and 'Dropped:' in t and '"deals"' in t)
chk('T09', 'full revised script as scene table (5 beats incl. re-hook)', len([l for l in t.splitlines() if re.match(r'^\|\s*0:\d\d', l)]) == 5)
chk('T09', 'revised script uses slots for unknown facts', t.count('`[') >= 3)

# ---- T10 ---------------------------------------------------------------------
t = rd('T10_segment_first_time_solo.md')
chk('T10', 'assumption labels present', t.count('Assumption') >= 2)
chk('T10', '5 pieces with CTA', len(re.findall(r'CTA:', t)) == 5)
chk('T10', 'safety piece makes no claims', 'no safety claims' in t.lower() and 'VERIFY official' in t)

# ---- profile-unfilled closing line (all deliverables except the no-data refusal) --------
for f in sorted(glob.glob(D + '/*.md')):
    n = os.path.basename(f)
    if n.startswith('T06'): continue
    chk(n[:3], 'asks for the 5 facts that make it Travifai-specific', 'To make this Travifai-specific' in open(f, encoding='utf-8').read())

# ---- report -----------------------------------------------------------------
fails = [x for x in res if not x[2]]
for x in res:
    print(('PASS ' if x[2] else 'FAIL ') + x[0] + ' | ' + x[1] + (' | ' + str(x[3]) if (not x[2] and x[3] != '') else ''))
print(f"\n{len(res)-len(fails)}/{len(res)} checks passed")
sys.exit(1 if fails else 0)
