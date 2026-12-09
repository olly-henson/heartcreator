"""Reel upload page: phone -> laptop over home Wi-Fi -> auto-edit -> Save + Copy caption.

Start:  py reels\\upload_server.py      (or double-click reels\\Start Reel Upload.bat)
Then on the phone (same Wi-Fi) open the address it prints, e.g. http://192.168.0.12:8800

- Raw uploads land in reels\\inbox\\, finished Reels in reels\\ready\\ (both kept out of git).
- One video is edited at a time with reel_editor.py (same look, trim start/end only).
- Standard library only. State lives in reels\\ready\\reels.json, so a restart keeps the list
  and re-queues anything that was mid-edit.
"""
import difflib, io, json, os, re, shutil, socket, subprocess, sys, threading, time, uuid
import urllib.request
from datetime import date
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, unquote
import ghl_poster as gp

HERE = os.path.dirname(os.path.abspath(__file__))
INBOX = os.path.join(HERE, "inbox")
READY = os.path.join(HERE, "ready")
STATE = os.path.join(READY, "reels.json")
EDITOR = os.path.join(HERE, "reel_editor.py")
PORT = 8800
CHUNK = 1 << 20
os.makedirs(INBOX, exist_ok=True)
os.makedirs(READY, exist_ok=True)
REFS = os.path.join(HERE, "reference")
os.makedirs(REFS, exist_ok=True)

lock = threading.Lock()
wake = threading.Event()
pwake = threading.Event()  # wakes the GHL poster (approve / retry)


def load():
    try:
        return json.load(open(STATE, encoding="utf-8"))
    except Exception:
        return []


def save(items):
    tmp = STATE + ".tmp"
    json.dump(items, open(tmp, "w", encoding="utf-8"), indent=1)
    os.replace(tmp, STATE)


def update(_reel_id, **kw):  # not "rid": callers pass rid= (calendar row id) as a field
    with lock:
        items = load()
        for it in items:
            if it["id"] == _reel_id:
                it.update(kw)
        save(items)


def caption_for(plan_path, words_path):
    """Caption line 1 = the hook (outcome-led header he reads out). Line 2 = the closing CTA sentence."""
    try:
        p = json.load(open(plan_path, encoding="utf-8"))
    except Exception:
        return ""
    hook = p["hook"][0].replace("'", "’").strip()
    try:
        text = " ".join(w["w"] for w in json.load(open(words_path, encoding="utf-8")))
    except Exception:
        text = ""
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    cta = next((s for s in reversed(sents) if re.search(r"\b(DM|comment)\b", s, re.I)), "")
    cta = re.sub(r"\b(feeling)\b", "FEELING", cta, flags=re.I) if re.search(r"\b(DM|comment)\b", cta, re.I) else cta
    cta = re.sub(r",\s*(FEELING)", r" \1", cta)
    cta = re.sub(r",\s+(and|or)\b", r" \1", cta)
    cta = cta.replace("'", "’").replace(" - ", " ").replace("—", " ")
    return hook + ("\n\n" + cta if cta else "")


# ── Hub calendar link (2026-11-04) ─────────────────────────────────────────────────────────────────────
# Each upload is matched to a Reel on the Hub calendar by its opening words, so Olly can bulk upload in any order.
# The calendar hook wording goes on screen (no mishearing); captions come from the Hub's Perfect Reel templates;
# Edited / Posted go back to the Hub calendar. Key = reels\.hubkey (git-ignored) = Pages secret REELS_KEY.
HUB_URL = "https://hub.ollyhenson.com/api/track/reels"
PLATS = ["instagram", "facebook", "tiktok", "youtube"]
PH = "VIDEO TITLE GOES HERE"
_hub_cache = {"t": 0, "d": None}
UA = {"User-Agent": "ReelUpload/1.0"}  # Cloudflare blocks Python's default User-Agent with a 403


def hub_key():
    try:
        return open(os.path.join(HERE, ".hubkey"), encoding="utf-8").read().strip()
    except OSError:
        return ""


def hub_get(fresh=False):
    """Calendar Reels not yet published + caption templates, or None if the Hub can't be reached."""
    if not fresh and _hub_cache["d"] and time.time() - _hub_cache["t"] < 60:
        return _hub_cache["d"]
    try:
        with urllib.request.urlopen(urllib.request.Request(HUB_URL + "?key=" + hub_key(), headers=UA), timeout=15) as r:
            d = json.load(r)
        if d.get("ok"):
            _hub_cache.update(t=time.time(), d=d)
            return d
    except Exception as e:
        print("hub get failed:", e)
    return None


def hub_stage(title, stage, slot=None, it=None):
    """it = the upload: its calendar Reel's id (rid) and calendar date (cal) go along, so the stage lands on THAT Reel,
    never on another calendar Reel with the same hook (2026-12-07, Olly: a re-used hook showed as Posted / got moved)."""
    if not title:
        return
    try:
        body = {"title": title, "stage": stage}
        if it:
            if it.get("rid"):
                body["rid"] = it["rid"]
            if it.get("cal") or it.get("date"):
                body["date"] = it.get("cal") or it.get("date")
        if slot:
            body["slot"] = slot   # the real posting time, so the Hub calendar shows the day it actually goes out (2026-11-05)
        req = urllib.request.Request(HUB_URL + "?key=" + hub_key(), data=json.dumps(body).encode(),
                                     headers={"content-type": "application/json", **UA}, method="POST")
        urllib.request.urlopen(req, timeout=15).read()
        _hub_cache["t"] = 0
    except Exception as e:
        print("hub stage failed:", e)


def norm(t):
    return re.sub(r"[^a-z0-9' ]", " ", t.lower().replace("’", "'")).split()


def match_score(hook, spoken):
    """Share of the hook's words said in order at the start of the video (0-1)."""
    h, sp = norm(hook), norm(spoken)[: len(norm(hook)) + 8]
    if not h or not sp:
        return 0.0
    m = difflib.SequenceMatcher(None, h, sp, autojunk=False)
    return sum(b.size for b in m.get_matching_blocks()) / len(h)


def taken_titles(items, skip_id=None):
    """(title, calendar date) pairs already claimed. 2026-12-02: a hook planned again (posted 9 Nov, back on 2 Dec)
    couldn't match its new take because the old posted Reel still held the title, so the video went to a look-alike
    hook. A POSTED Reel only holds its own calendar date now; anything not yet posted holds the title on any date."""
    out = set()
    for it in items:
        if it.get("match") and it["id"] != skip_id and it["status"] != "failed":
            out.add((it["match"].lower(), it.get("date", "") if it["status"] == "posted" else "*"))
    return out


def candidates(hub, items, skip_id=None):
    taken = taken_titles(items, skip_id)
    return [r for r in (hub or {}).get("reels", []) if r["stage"] in ("", "edited")
            and (r["title"].lower(), "*") not in taken and (r["title"].lower(), r["date"]) not in taken]


def best_match(spoken, cands):
    scored = sorted(((match_score(r["title"], spoken), r) for r in cands), key=lambda x: -x[0])
    if scored and scored[0][0] >= 0.5:
        return scored[0][1], round(scored[0][0], 2)
    return None, round(scored[0][0], 2) if scored else 0.0


def captions_for(title, offer, hub):
    """The Hub's captions exactly as they are per platform (Olly 2026-11-04: keep the layout); only the CTA set changes."""
    tpl = ((hub or {}).get("captions") or {}).get(offer or "video") or {}
    return {pl: (tpl.get(pl) or "").replace(PH, title) for pl in PLATS}


CTA_VERB = re.compile(r"\b(comment|dm|message|type|write|send)\b")


def spoken_offer(raw):
    """The keyword he actually asked for near the end: ATTRACT -> attract, FEELING / EMOTION -> scale, VIDEO -> video."""
    try:
        words = json.load(open(os.path.splitext(raw)[0] + ".words.json", encoding="utf-8"))
    except Exception:
        return None
    tail = " ".join(w["w"] for w in words[-60:]).lower()
    hits = []
    for k, o in (("attract", "attract"), ("feeling", "scale"), ("emotion", "scale"), ("video", "video")):
        i = tail.rfind(k)
        if i >= 0 and CTA_VERB.search(tail[max(0, i - 60):i]):
            hits.append((i, o))
    return max(hits)[1] if hits else None


def words_only(raw, log):
    py = sys.executable.replace("pythonw.exe", "python.exe")
    r = subprocess.run([py, EDITOR, raw, raw + ".tmp.mp4", "--words-only"], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    log.write(r.stdout + r.stderr)
    m = re.search(r"^FIRSTWORDS (.+)$", r.stdout, re.M)
    if r.returncode != 0 or not m:
        raise RuntimeError((r.stdout + r.stderr)[-400:])
    return json.loads(m.group(1))


def worker():
    while True:
        with lock:
            items = load()
            job = next((it for it in items if it["status"] == "queued"), None)
            if job:
                job["status"] = "editing"
                job["started"] = time.time()
                save(items)
        if not job:
            wake.wait(30)
            wake.clear()
            continue
        out = os.path.join(READY, job["id"] + ".mp4")
        log = os.path.join(READY, job["id"] + ".log")
        try:
            with open(log, "w", encoding="utf-8") as lf:
                hub = hub_get(fresh=True)
                if not job.get("picked"):  # matched by its opening words unless Olly picked the hook himself
                    spoken = words_only(job["raw"], lf)
                    with lock:
                        cands = candidates(hub, load(), job["id"])
                    m, score = best_match(spoken, cands)
                    job["match"], job["offer"], job["spoken"], job["score"] = (m or {}).get("title", ""), (m or {}).get("offer", "video"), spoken, score
                    job["rid"], job["cal"] = (m or {}).get("rid", ""), (m or {}).get("cal") or (m or {}).get("date", "")
                    update(job["id"], match=job["match"], offer=job["offer"], spoken=spoken, score=score, date=(m or {}).get("date", ""),
                           rid=job["rid"], cal=job["cal"])
                lf.flush()
                py = sys.executable.replace("pythonw.exe", "python.exe")
                cmd = [py, EDITOR, job["raw"], out] + (["--hook", job["match"]] if job.get("match") else [])
                r = subprocess.run(cmd, stdout=lf, stderr=subprocess.STDOUT,
                                   creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            if r.returncode != 0 or not os.path.exists(out):
                raise RuntimeError(open(log, encoding="utf-8", errors="replace").read()[-400:])
            plan = out + ".plan.json"
            hook = ""
            try:
                hook = json.load(open(plan, encoding="utf-8"))["hook"][0]
            except Exception:
                pass
            said = spoken_offer(job["raw"])  # the keyword he said beats the calendar's CTA
            if said:
                job["offer"] = said
            caps = captions_for(hook or job.get("match"), job.get("offer"), hub) if hub and hub.get("captions") else {}
            cap = caps.get("instagram") or caption_for(plan, os.path.splitext(job["raw"])[0] + ".words.json")
            try:  # YouTube only counts it as a Short at 3:00 or under (warning on the page)
                pj = json.load(open(plan, encoding="utf-8"))
                length = round(pj.get("length") or pj["trim"][1] - pj["trim"][0], 1)
            except Exception:
                length = 0
            update(job["id"], status="ready", media_url="", media_id="", thumb_url="", file=job["id"] + ".mp4", hook=hook, length=length, caption=cap, captions=caps, offer=job.get("offer"), finished=time.time())
            # 2026-11-11: a re-edit must re-upload, or GHL posts the OLD video (media_url was kept from the first approve)
            if job.get("match"):
                hub_stage(job["match"], "edited", it=job)
        except Exception as e:
            update(job["id"], status="failed", error=str(e)[-400:])


PAGE = r"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Reel Upload</title>
<style>
:root{--bg:#f6f4fb;--card:#fff;--ink:#1d1830;--mut:#6b6580;--pur:#6c3fd1;--grn:#10b956;--red:#d0343f;--line:#e6e1f2}
@media (prefers-color-scheme:dark){:root{--bg:#141220;--card:#1f1c2e;--ink:#f2effa;--mut:#a39dba;--line:#2e2a42}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.4 -apple-system,system-ui,sans-serif;padding:16px 16px 60px}
h1{font-size:22px;margin:4px 0 2px}.sub{color:var(--mut);font-size:14px;margin:0 0 16px}
.drop{display:block;background:var(--pur);color:#fff;text-align:center;border-radius:16px;padding:22px 16px;font-weight:700;font-size:18px}
.drop small{display:block;font-weight:400;opacity:.85;font-size:13px;margin-top:4px}
input[type=file]{position:absolute;opacity:0;width:1px;height:1px;overflow:hidden}
.drop{position:relative}#msg{font-size:14px;color:var(--mut);margin-top:8px;min-height:1em}
.up{margin-top:10px}.bar{height:8px;background:var(--line);border-radius:4px;overflow:hidden;margin-top:6px}.bar i{display:block;height:100%;background:var(--pur);width:0}
h2{font-size:15px;text-transform:uppercase;letter-spacing:.06em;color:var(--mut);margin:26px 0 8px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin-bottom:12px}
.hook{font-weight:700;margin-bottom:6px}.meta{color:var(--mut);font-size:13px}
.st{display:inline-block;font-size:12px;font-weight:700;padding:2px 8px;border-radius:99px;background:var(--line);color:var(--ink)}
.st.ready{background:var(--grn);color:#fff}.st.failed{background:var(--red);color:#fff}.st.editing{background:var(--pur);color:#fff}
video{width:100%;border-radius:10px;background:#000;margin:10px 0;max-height:60vh}
textarea{width:100%;min-height:96px;border:1px solid var(--line);border-radius:10px;padding:10px;font:inherit;background:var(--bg);color:var(--ink)}
.row{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
button,.btn{flex:1;min-width:120px;border:0;border-radius:10px;padding:12px;font:600 15px system-ui;background:var(--pur);color:#fff;text-align:center;text-decoration:none}
.ghost{background:transparent;border:1px solid var(--line);color:var(--ink)}
.tip{font-size:13px;color:var(--mut);margin-top:8px}.err{color:var(--red);font-size:13px;white-space:pre-wrap;margin-top:6px}
.empty{color:var(--mut);font-size:14px}
.approve{background:var(--grn);font-size:17px;padding:14px}.when{font-weight:700;color:var(--pur);font-size:14px;margin-bottom:4px}
.res{font-size:13px;color:var(--mut);margin-top:4px}
.todo{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:4px 14px}
.todo div{padding:9px 0;border-bottom:1px solid var(--line);font-weight:600}.todo div:last-child{border:0}.todo small{display:block;font-weight:400;color:var(--mut);font-size:12px}
.match{font-size:13px;margin:2px 0 6px;color:var(--grn);font-weight:600}.match.no{color:var(--red)}
select{width:100%;border:1px solid var(--line);border-radius:10px;padding:10px;font:inherit;background:var(--bg);color:var(--ink);margin-top:6px}
.plats{display:flex;gap:6px;margin:4px 0 6px}.plats button{min-width:0;padding:8px 4px;font-size:13px}
</style></head><body>
<h1>Reel Upload</h1><p class="sub">Pick all your raw videos in any order. The laptop matches each one to its hook on the calendar and edits them one at a time.</p>
<label class="drop">Upload raw videos<small>Best way: in Photos run the <b>Send to Reel Upload</b> shortcut and tick them all (Do Not Disturb on, screen on). This button works for one or two short videos</small><input id="f" type="file" accept="video/*" multiple></label>
<div id="msg"></div>
<label class="drop ghost" style="margin-top:10px;padding:14px;font-size:15px">Upload a reference Reel<small style="color:var(--mut)">Your best posted Reels, so the style stays the same. Not edited.</small><input id="rf" type="file" accept="video/*" multiple></label>
<div id="ups"></div>
<h2 id="todoh">Waiting for videos</h2><div id="todo"></div>
<h2>To approve</h2><div id="ready"></div>
<h2>Scheduled</h2><div id="sched"></div>
<h2>Being edited</h2><div id="work"></div>
<h2>Posted</h2><div id="posted"></div>
<script>
const $=s=>document.querySelector(s);
const esc=s=>(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let queue=[],busy=false;
const msg=t=>$('#msg').textContent=t;
$('#f').onclick=()=>msg('Opening Photos... After you tap Add, your iPhone can take a minute to get the video ready. Keep this page open.');
$('#rf').onclick=()=>msg('Opening Photos...');
$('#rf').onchange=e=>{const fs=[...e.target.files];if(!fs.length){msg('');return}msg('Sending '+fs.length+' reference Reel'+(fs.length>1?'s':'')+'...');for(const f of fs){f.ref=1;queue.push(f)}setTimeout(()=>{e.target.value=''},0);next();};
$('#f').onchange=e=>{const fs=[...e.target.files];if(!fs.length){msg('');return}msg(fs.length+' video'+(fs.length>1?'s':'')+' picked. Sending to the laptop...');for(const f of fs)queue.push(f);setTimeout(()=>{e.target.value=''},0);next();};
// Keep the screen on while sending (2026-11-04): iOS stops a web page's upload the moment it locks or you leave it
let wl=null;async function awake(on){try{if(on&&!wl&&navigator.wakeLock){wl=await navigator.wakeLock.request('screen');wl.addEventListener('release',()=>{wl=null})}if(!on&&wl){await wl.release();wl=null}}catch(e){}}
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible'&&(busy||queue.length))awake(true)});
function next(){if(busy||!queue.length){if(!busy&&!queue.length)awake(false);return}awake(true);busy=true;const f=queue.shift();
 const d=document.createElement('div');d.className='card up';d.innerHTML=`<div class="meta">${esc(f.name)} · ${(f.size/1048576).toFixed(0)} MB</div><div class="bar"><i></i></div>`;$('#ups').prepend(d);
 // Sent in 50 MB pieces (2026-11-08): the Cloudflare Tunnel link caps one request at 100 MB. Each piece retries 3x.
 const PS=50*1048576,parts=Math.max(1,Math.ceil(f.size/PS)),up=[...crypto.getRandomValues(new Uint8Array(6))].map(b=>b.toString(16).padStart(2,'0')).join('');
 let x=null,tries=0,last=Date.now(),done=false;
 const fin=ok=>{done=true;d.querySelector('.meta').textContent+=ok?(f.ref?' · saved as a reference':' · uploaded, queued for editing'):' · upload failed (check signal, then pick it again)';if(!queue.length)msg(ok?'Sent. The laptop is editing it now (see below).':'Upload failed. Try again.');if(ok)setTimeout(()=>d.remove(),4000);busy=false;refresh();next();};
 // Watchdog (2026-11-04): leaving the page kills the upload without telling it, which left the page "busy" forever
 // and new picks did nothing. No progress for 30s while visible = give up, say so, move on.
 const dog=setInterval(()=>{if(done){clearInterval(dog);return}if(document.visibilityState==='visible'&&Date.now()-last>30000){clearInterval(dog);done=true;try{x.abort()}catch(e){}d.querySelector('.meta').textContent+=' · stopped (the page was closed or the phone locked). Pick it again.';busy=false;msg('An upload stopped part way. Pick that video again.');next();}},3000);
 const retry=i=>{if(++tries<4){last=Date.now();setTimeout(()=>send(i),2000)}else fin(false)};
 function send(i){x=new XMLHttpRequest();x.open('POST',f.ref?'/upload?ref=1':'/upload');x.setRequestHeader('X-Name',encodeURIComponent(f.name));
  x.setRequestHeader('X-Upload',up);x.setRequestHeader('X-Part',i);x.setRequestHeader('X-Parts',parts);x.setRequestHeader('X-Offset',i*PS);x.setRequestHeader('X-Size',f.size);
  x.upload.onprogress=p=>{last=Date.now();if(p.lengthComputable)d.querySelector('i').style.width=(100*(i*PS+p.loaded)/f.size)+'%'};
  x.onabort=()=>{if(!done){done=true;busy=false;next();}};
  x.onerror=()=>{if(!done)retry(i)};
  x.onload=()=>{if(done)return;if(x.status==200){tries=0;if(i<parts-1)send(i+1);else fin(true)}else retry(i)};
  x.send(f.slice(i*PS,Math.min(f.size,(i+1)*PS)));}
 send(0);}
async function act(id,a){await fetch('/'+a+'/'+id,{method:'POST'});refresh();}
async function copyCap(id,btn){const t=document.getElementById('cap-'+id).value;
 try{await navigator.clipboard.writeText(t)}catch(e){const ta=document.getElementById('cap-'+id);ta.select();document.execCommand('copy')}
 btn.textContent='Copied ✓';setTimeout(()=>btn.textContent='Copy caption',1500);
 saveCap(id,t);}
async function saveVid(id,file,btn){
 try{const r=await fetch('/video/'+file);const b=await r.blob();const fl=new File([b],file,{type:'video/mp4'});
  if(navigator.canShare&&navigator.canShare({files:[fl]})){await navigator.share({files:[fl]});return;}}catch(e){if(e.name==='AbortError')return;}
 location.href='/video/'+file+'?dl=1';}
let editing=new Set();
let hubReels=null;const capPlat={};const PL={instagram:'Instagram',facebook:'Facebook',tiktok:'TikTok',youtube:'YouTube'};
async function loadHub(){try{const d=await (await fetch('/hub-reels')).json();hubReels=d.ok?d:null}catch(e){hubReels=null}}
function fmtDay(iso){const d=new Date(iso+'T00:00:00');return d.toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short'})}
function pickOpts(it){const opts=(hubReels&&hubReels.reels||[]).filter(r=>r.stage===''||r.title===it.match);
 return '<option value="">'+(it.match?'Change the hook…':'Pick the hook from the calendar…')+'</option>'+opts.map(r=>`<option value="${esc(r.title)}">${esc(r.title)} (${fmtDay(r.date)})</option>`).join('')+'<option value="__spoken">Use what I said (no calendar hook)</option>';}
async function repick(id,sel){const v=sel.value;if(!v)return;await fetch('/match/'+id,{method:'POST',body:v==='__spoken'?'':v});msg('Re-editing with that hook. It takes about 2 minutes.');refresh();}
function showPlat(id,pl){const it=window._items[id];capPlat[id]=pl;const ta=document.getElementById('cap-'+id);ta.value=(it.captions&&it.captions[pl])||it.caption||'';
 document.querySelectorAll('#plats-'+id+' button').forEach(b=>b.className=b.dataset.p===pl?'':'ghost');}
// Only redraw a list when it actually changed: redrawing every 8s rebuilt the video players and killed playback (2026-11-04)
const lastH={};function setH(sel,h){if(lastH[sel]===h)return;lastH[sel]=h;$(sel).innerHTML=h;}
function whenTxt(iso){if(!iso)return'';return new Date(iso).toLocaleString('en-GB',{timeZone:'Africa/Windhoek',weekday:'short',day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'})}
async function delReel(id,btn){if(btn.dataset.sure!=='1'){btn.dataset.sure='1';btn.textContent='Tap again to delete';setTimeout(()=>{btn.dataset.sure='';btn.textContent='Delete'},3000);return}btn.disabled=true;btn.textContent='Deleting…';await fetch('/delete/'+id,{method:'POST'});msg('Deleted. It will not be posted.');refresh();}
async function approve(id,btn){btn.disabled=true;btn.textContent='Scheduling…';await fetch('/approve/'+id,{method:'POST'});msg('Approved. It\'s being uploaded to GHL and booked into the next free slot.');refresh();}
async function unsched(id,btn){if(!confirm('Take this Reel off the schedule? It goes back to To approve.'))return;btn.disabled=true;btn.textContent='Removing…';await fetch('/unschedule/'+id,{method:'POST'});refresh();}
function saveCap(id,t){fetch('/caption/'+id+'?p='+(capPlat[id]||'instagram'),{method:'POST',body:t})}
async function refresh(){let items;try{items=await (await fetch('/list')).json()}catch(e){return}
 window._items={};for(const it of items)window._items[it.id]=it;
 if(!hubReels)await loadHub();
 if(hubReels){const have=new Set(items.filter(it=>it.match&&it.status!=='failed').map(it=>it.match.toLowerCase()));
  const today=new Date().toISOString().slice(0,10);
  const due=hubReels.reels.filter(r=>r.stage===''&&!have.has(r.title.toLowerCase())&&(r.recorded||r.date===today));
  $('#todoh').textContent='Waiting for videos ('+due.length+')';
  // Getting ahead (Olly 2026-11-05): how far the uploads reach, and the next Reels on the calendar to send, in order.
  // Moves on every time an upload matches a hook. (The Hub sends Reels up to 14 days ahead.)
  const open=hubReels.reels.filter(r=>r.stage===''&&!have.has(r.title.toLowerCase())).sort((a,b)=>a.date<b.date?-1:a.date>b.date?1:0);
  const loc=x=>x.toLocaleDateString('en-CA'),todayL=loc(new Date());let upto='';if(open.length&&open[0].date>todayL){const d=new Date(open[0].date+'T00:00:00');d.setDate(d.getDate()-1);upto=loc(d)<todayL?'':loc(d);}
  const ahead=open.filter(r=>!due.includes(r)).slice(0,6);
  $('#todo').innerHTML=(due.length?'<div class="todo">'+due.map(r=>`<div>${esc(r.title)}<small>${fmtDay(r.date)}${r.recorded?' · recorded':''}</small></div>`).join('')+'</div>':'<p class="empty">Every recorded Reel on the calendar is uploaded.</p>')
   +(upto?`<p class="empty">Uploaded up to ${upto===todayL?'today':fmtDay(upto)} ✓</p>`:'')
   +(ahead.length?`<h3 style="margin:14px 0 6px;font-size:15px">Next on the calendar</h3><div class="todo">${ahead.map((r,i)=>`<div>${i===0?'<b>Next: </b>':''}${esc(r.title)}<small>${fmtDay(r.date)}</small></div>`).join('')}</div>`:(open.length?'':'<p class="empty">Nothing else on the calendar yet. Add Reels in the content generator.</p>'));}
 else{$('#todoh').textContent='Waiting for videos';$('#todo').innerHTML='<p class="empty">Can\'t reach the Hub calendar right now. Uploads still get edited, using what you said as the hook.</p>';}
 const r=[],w=[],p=[],s=[];
 // Duplicates (Olly 2026-11-05): the same video uploaded twice says so, with one Delete button, instead of "Not matched"
 const dupOf={},seen={},key=t=>String(t||'').toLowerCase().replace(/[^a-z0-9 ]/g,'').split(/\s+/).filter(Boolean).slice(0,25).join(' ');
 for(const it of items.slice().sort((a,b)=>(a.uploaded||0)-(b.uploaded||0))){const k=key(it.spoken);if(k.split(' ').length<8)continue;if(seen[k])dupOf[it.id]=seen[k];else seen[k]=it;}
 for(const it of items.slice().reverse()){
  if(it.status==='ready'&&dupOf[it.id]){const o=dupOf[it.id];
   r.push(`<div class="card" id="card-${it.id}"><div class="hook">${esc(it.hook||it.name)}</div>
   <div class="match no">Duplicate: you've already uploaded this video${o.match?' (“'+esc(o.match)+'”)':''}. Delete this copy?</div>
   <div class="row"><button class="approve" onclick="delReel('${it.id}',this)">Delete duplicate</button></div></div>`);continue}
  if(it.status==='ready'){if(editing.has(it.id)&&document.getElementById('card-'+it.id)){r.push(document.getElementById('card-'+it.id).outerHTML);continue}
   const pl=capPlat[it.id]||'instagram';const hasCaps=it.captions&&it.captions.instagram;
   r.push(`<div class="card" id="card-${it.id}"><div class="hook">${esc(it.hook||it.name)}</div>
   ${it.match?`<div class="match">✓ Matched to the calendar</div>`:`<div class="match no">Not matched to a calendar hook${it.spoken?' (heard: “'+esc(it.spoken.split(' ').slice(0,12).join(' '))+'…”)':''}</div>`}
   <select onchange="repick('${it.id}',this)">${pickOpts(it)}</select>
   <video src="/video/${it.file}?v=${Math.round(it.finished||0)}" controls playsinline preload="metadata"></video>
   ${hasCaps?`<div class="plats" id="plats-${it.id}">${Object.keys(PL).map(k=>`<button data-p="${k}" class="${k===pl?'':'ghost'}" onclick="showPlat('${it.id}','${k}')">${PL[k]}</button>`).join('')}</div>`:''}
   <textarea id="cap-${it.id}" onfocus="editing.add('${it.id}')" onblur="editing.delete('${it.id}');saveCap('${it.id}',this.value)">${esc(hasCaps?it.captions[pl]:it.caption)}</textarea>
   ${it.length>179.5?`<div class="err">This Reel is ${Math.floor(it.length/60)}:${String(Math.round(it.length%60)).padStart(2,'0')} long. YouTube only counts it as a Short at 3:00 or under, so it would go up there as a normal video.</div>`:''}
   ${it.post_error?`<div class="err">${esc(it.post_error)}</div>`:''}<div class="row"><button class="approve" onclick="approve('${it.id}',this)">✓ Approve and schedule</button></div>
   <div class="tip">Approve books the next free slot from today and schedules it on Instagram, Facebook, TikTok and YouTube with each platform's caption.</div>
   <div class="row"><button class="ghost" onclick="saveVid('${it.id}','${it.file}',this)">Save to Photos</button><button class="ghost" onclick="copyCap('${it.id}',this)">Copy caption</button><button class="ghost" onclick="delReel('${it.id}',this)">Delete</button></div></div>`);}
  else if(it.status==='scheduled')s.push(`<div class="card"><div class="when">${whenTxt(it.slot)}</div><div class="hook">${esc(it.hook||it.name)}</div>
   <div class="res">${Object.keys(it.ghl||{}).map(k=>PL[k]).join(' · ')}</div>${it.post_error?`<div class="err">${esc(it.post_error)}</div>`:''}
   <div class="row"><button class="ghost" onclick="unsched('${it.id}',this)">Unschedule</button></div></div>`);
  else if(it.status==='posted')p.push(`<div class="card"><div class="hook">${esc(it.hook||it.name)}</div>${it.slot?`<div class="res">${whenTxt(it.slot)} · ${Object.entries(it.results||{}).map(([k,v])=>(it.links&&it.links[k]?`<a href="${it.links[k]}" target="_blank" rel="noopener">${PL[k]}</a>`:PL[k])+(v==='published'?' ✓':' ✗')).join(' · ')||'marked by hand'}</div>`:''}${it.post_error?`<div class="err">${esc(it.post_error)}</div>`:''}</div>`);
  else{const lab={queued:'Waiting',editing:'Editing now',failed:'Failed',approved:'Waiting to schedule',scheduling:'Uploading to GHL',post_failed:'Scheduling failed'}[it.status];
   const mins=it.status==='editing'?` · started ${Math.round((Date.now()/1000-it.started)/60)} min ago (about 7 min for a 3-min Reel)`:'';
   w.push(`<div class="card"><span class="st ${it.status}">${lab}</span> <span class="meta">${esc(it.match||it.name)}${mins}</span>${it.status==='failed'?`<div class="err">${esc(it.error)}</div><div class="row"><button class="ghost" onclick="act('${it.id}','retry')">Try again</button></div>`:''}${it.status==='post_failed'?`<div class="err">${esc(it.post_error)}</div><div class="row"><button class="ghost" onclick="act('${it.id}','retrypost')">Try again</button><button class="ghost" onclick="unsched('${it.id}',this)">Cancel</button></div>`:''}</div>`);}
 }
 setH('#ready',r.join('')||'<p class="empty">Nothing ready yet.</p>');
 setH('#work',w.join('')||'<p class="empty">Nothing in the queue.</p>');
 s.sort((a,b)=>a.localeCompare(b));
 setH('#sched',items.filter(it=>it.status==='scheduled').sort((a,b)=>(a.slot||'').localeCompare(b.slot||'')).map(it=>s.find(x=>x.includes(`unsched('${it.id}'`))).join('')||'<p class="empty">Nothing scheduled.</p>');
 setH('#posted',p.slice(0,10).join('')||'<p class="empty">None yet.</p>');}
refresh();setInterval(loadHub,60000);setInterval(()=>{if(!document.activeElement||document.activeElement.tagName!=='TEXTAREA')refresh()},8000);
</script></body></html>"""


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body=b"", ctype="text/plain; charset=utf-8"):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/":
            return self.send(200, PAGE, "text/html; charset=utf-8")
        if u.path == "/hub-reels":
            d = hub_get()
            return self.send(200, json.dumps({"ok": True, "reels": d["reels"]} if d else {"ok": False}), "application/json")
        if u.path == "/list":
            with lock:
                items = load()
            return self.send(200, json.dumps(items), "application/json")
        m = re.fullmatch(r"/video/([0-9a-f]{12}\.mp4)", u.path)
        if m:
            return self.video(os.path.join(READY, m.group(1)), "dl=1" in u.query)
        self.send(404, "not found")

    def video(self, path, download):
        if not os.path.exists(path):
            return self.send(404, "not found")
        size = os.path.getsize(path)
        start, end = 0, size - 1
        rng = self.headers.get("Range")
        m = re.match(r"bytes=(\d*)-(\d*)", rng or "")
        if m:
            if m.group(1):
                start = int(m.group(1))
                if m.group(2):
                    end = min(int(m.group(2)), size - 1)
            elif m.group(2):
                start = max(0, size - int(m.group(2)))
            self.send_response(206)
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        else:
            self.send_response(200)
        self.send_header("Content-Type", "video/mp4")
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Cache-Control", "no-store")  # a re-edit keeps the same file name: never play an old copy
        self.send_header("Content-Length", str(end - start + 1))
        if download:
            self.send_header("Content-Disposition", 'attachment; filename="Reel.mp4"')
        self.end_headers()
        with open(path, "rb") as f:
            f.seek(start)
            left = end - start + 1
            try:
                while left > 0:
                    b = f.read(min(CHUNK, left))
                    if not b:
                        break
                    self.wfile.write(b)
                    left -= len(b)
            except (ConnectionError, OSError):
                pass

    def do_POST(self):
        u = urlparse(self.path)
        n = int(self.headers.get("Content-Length") or 0)
        if u.path == "/upload":
            name = os.path.basename(unquote(self.headers.get("X-Name") or "video.mov"))
            ext = os.path.splitext(name)[1].lower() or ".mov"
            if ext not in (".mov", ".mp4", ".m4v", ".hevc"):
                ext = ".mov"
            # Pieces (2026-11-08): the phone sends big videos in 50 MB parts sharing one X-Upload id
            up = re.sub(r"[^0-9a-f]", "", (self.headers.get("X-Upload") or "").lower())[:12]
            parts = int(self.headers.get("X-Parts") or 1)
            idx = int(self.headers.get("X-Part") or 0)
            off = int(self.headers.get("X-Offset") or 0)
            size = int(self.headers.get("X-Size") or n)
            rid = up if len(up) == 12 else uuid.uuid4().hex[:12]
            ref = "ref=1" in u.query
            stem = re.sub(r"[^\w.-]", "_", os.path.splitext(name)[0]) + "-" + rid if ref else rid
            raw = os.path.join(REFS if ref else INBOX, stem + ext)
            part = raw + ".part"
            left = n
            try:
                if idx and not os.path.exists(part):
                    return self.send(400, "missing earlier part")
                with open(part, "r+b" if idx else "wb") as f:
                    f.seek(off)
                    while left > 0:
                        b = self.rfile.read(min(CHUNK, left))
                        if not b:
                            break
                        f.write(b)
                        left -= len(b)
            except (ConnectionError, OSError):
                pass
            if left > 0 or n == 0:
                if parts == 1:
                    try:
                        os.remove(part)
                    except OSError:
                        pass
                return self.send(400, "upload incomplete")
            if idx < parts - 1:
                return self.send(200, "part")
            if os.path.getsize(part) != size:
                try:
                    os.remove(part)
                except OSError:
                    pass
                return self.send(400, "upload incomplete")
            os.replace(part, raw)
            if ref:
                return self.send(200, rid)
            with lock:
                items = load()
                items.append({"id": rid, "name": name, "raw": raw, "status": "queued", "uploaded": time.time()})
                save(items)
            wake.set()
            return self.send(200, rid)
        body = self.rfile.read(n) if n else b""
        m = re.fullmatch(r"/(posted|unpost|retry|caption|match|approve|unschedule|retrypost|delete)/([0-9a-f]{12})", u.path)
        if not m:
            return self.send(404, "not found")
        a, rid = m.groups()
        with lock:
            cur = next((it for it in load() if it["id"] == rid), {})
        if a == "approve" and cur.get("status") == "ready":
            update(rid, status="approved", approved=time.time())
            pwake.set()
        elif a == "retrypost" and cur.get("status") == "post_failed":
            update(rid, status="approved", post_error="")
            pwake.set()
        elif a == "unschedule" and cur.get("status") in ("scheduled", "post_failed"):
            left = gp.unschedule(cur)
            if left:
                update(rid, ghl=left, post_error="Some posts had already gone out: " + ", ".join(left))
            else:  # back to ready; keeps the uploaded media so a re-approve doesn't upload again
                update(rid, status="ready", slot="", ghl={}, post_error="", far_ok=False)
                hub_stage(cur.get("match"), "edited", it=cur)
        elif a == "posted":
            update(rid, status="posted", posted=time.time())
            hub_stage(cur.get("match"), "posted", it=cur)
        elif a == "unpost":
            update(rid, status="ready")
            hub_stage(cur.get("match"), "edited", it=cur)
        elif a == "match":  # Olly picked the hook (or "" = use what he said): re-edit with it
            title = body.decode("utf-8", "replace").strip()
            hub = hub_get()
            r = next((x for x in (hub or {}).get("reels", []) if x["title"] == title), None)
            if cur.get("match") and cur.get("match") != title:
                hub_stage(cur["match"], "", it=cur)
            update(rid, status="queued", picked=True, match=title if r else "", offer=(r or {}).get("offer", "video"), date=(r or {}).get("date", ""),
                   rid=(r or {}).get("rid", ""), cal=(r or {}).get("cal") or (r or {}).get("date", ""), error="")
            wake.set()
        elif a == "delete" and cur.get("status") in ("ready", "failed"):
            with lock:
                items = [it for it in load() if it["id"] != rid]
                save(items)
            # 2026-11-08: free its calendar hook, or a re-recorded take can't match it (stuck on "edited")
            if cur.get("match") and not any(it.get("match") == cur["match"] and (it.get("cal") or it.get("date")) == (cur.get("cal") or cur.get("date")) for it in items):
                hub_stage(cur["match"], "", it=cur)
            for f in (cur.get("raw"), os.path.join(READY, cur.get("file") or "")):
                for g in (f, (f or "") + ".cover.jpg", (f or "") + ".plan.json"):
                    try:
                        if g and os.path.isfile(g):
                            os.remove(g)
                    except OSError:
                        pass
        elif a == "retry":
            update(rid, status="queued", error="")
            wake.set()
        elif a == "caption":
            txt, pl = body.decode("utf-8", "replace"), (re.search(r"p=(\w+)", u.query or "") or [None, "instagram"])[1]
            caps = dict(cur.get("captions") or {})
            if caps and pl in PLATS:
                caps[pl] = txt
            update(rid, captions=caps, **({"caption": txt} if pl == "instagram" or not caps else {}))
        self.send(200, "ok")


def drop_posted_raws():
    """2026-12-07 (Olly): "it doesn't keep the raw copies on the local drive ... I've got them on my phone and I only
    delete them once they've been posted." Once a Reel is POSTED its raw upload is deleted from the inbox (only the
    video file: the .words.json / .txt transcripts stay for the Hub's Reel search). Not-yet-posted raws stay, so a
    re-edit still works until it goes out. Runs at start-up and every 10 min, so manual "Posted" taps are covered too."""
    freed = 0
    with lock:
        items = load()
    # 2026-12-07 (Olly: "only delete the videos that have been posted ... keep the thumbnails"): the finished edit in
    # ready/ goes too (<id>.mp4 + the GHL-size <id>.small.mp4; the posted copy lives in GHL). Covers, plans, logs stay.
    for it in items:
        if it.get("status") != "posted":
            continue
        raw = it.get("raw") or ""
        vids = [os.path.join(READY, it["id"] + ".mp4"), os.path.join(READY, it["id"] + ".small.mp4")]
        if raw and os.path.dirname(os.path.abspath(raw)) == os.path.abspath(INBOX):
            vids.append(raw)
        for v in vids:
            if os.path.isfile(v):
                try:
                    freed += os.path.getsize(v)
                    os.remove(v)
                except OSError as e:
                    print("video delete failed:", v, e)
    if freed:
        print("deleted posted videos: %.1f GB" % (freed / 1e9))


# ── GHL poster (2026-11-04): approved Reels -> next free slot -> one scheduled post per platform ─────────────
def taken_slots(items, skip_id=None):
    return {it["slot"] for it in items if it.get("slot") and it["id"] != skip_id and it["status"] in ("approved", "scheduling", "scheduled", "posted", "post_failed")}


def rebalance():
    """Olly 2026-11-08: lowering a day's Reel number in the Hub must move that day's spare GHL posts on too.
    For every posting day from today: if it holds more Reels (scheduled + posted) than its Hub number, the latest
    scheduled ones (not due within the hour) come off GHL and are re-booked on the first free slot after that day,
    through the normal poster path (status approved + slot kept), which also tells the Hub the new day."""
    hub = hub_get(fresh=True)
    if not hub:
        return 0
    targets = hub.get("targets") or {}
    counts = {}
    for r in hub.get("reels", []):
        counts[r["date"]] = counts.get(r["date"], 0) + 1
    now = gp.datetime.now(gp.timezone.utc)
    safe = (now + gp.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    today = (now.astimezone(gp.WH) - gp.timedelta(hours=6)).date()
    with lock:
        items = load()
    per_day = {}
    for it in items:
        if it.get("slot") and it["status"] in ("approved", "scheduling", "scheduled", "posted"):
            per_day.setdefault(gp.day_of(it["slot"]), []).append(it)
    moved = 0
    for d in sorted(per_day):
        if d < today:
            continue
        extra = len(per_day[d]) - int(targets.get(d.isoformat(), gp.MIN_A_DAY))
        if extra <= 0:
            continue
        movable = sorted((it for it in per_day[d] if it["status"] == "scheduled" and it["slot"] > safe), key=lambda it: it["slot"])
        for it in movable[max(0, len(movable) - extra):]:
            left = gp.unschedule(it)
            if left:   # part of it already went out or GHL refused: leave it where it is
                update(it["id"], ghl=left, post_error="Couldn't move it off a day you lowered: " + ", ".join(left))
                continue
            with lock:
                taken = taken_slots(load(), it["id"])
            new = gp.next_slot(taken, targets=targets, counts=counts, start=(d + gp.timedelta(days=1)).isoformat())
            update(it["id"], status="approved", slot=new, ghl={}, post_error="", moved_from=it["slot"])
            print("moved", it["id"], it["slot"], "->", new)   # id, not title: emoji titles crash a cp1252 console
            moved += 1
    return moved


TEXTS_STATE = os.path.join(READY, "texts_pushed.json")


def push_texts():
    """2026-12-02 (Olly: search for Reels to send by what's said, e.g. "present moment"): sends each posted Reel's full
    transcript to the Hub (KV "reeltexts", keyed by the GHL media url the Reel library groups on). Only new ones."""
    try:
        done = set(json.load(open(TEXTS_STATE, encoding="utf-8")))
    except Exception:
        done = set()
    with lock:
        items = load()
    out = {}
    for it in items:
        m = it.get("media_url", "")
        if it["status"] != "posted" or not m or m in done:
            continue
        wj = os.path.splitext(it.get("raw", ""))[0] + ".words.json"
        try:
            out[m] = " ".join(w["w"] for w in json.load(open(wj, encoding="utf-8")))
        except Exception:
            continue
    if not out:
        return 0
    req = urllib.request.Request(HUB_URL + "?key=" + hub_key(), data=json.dumps({"transcripts": out}).encode(),
                                 headers={"content-type": "application/json", **UA}, method="POST")
    urllib.request.urlopen(req, timeout=60).read()
    json.dump(sorted(done | set(out)), open(TEXTS_STATE, "w", encoding="utf-8"))
    return len(out)


THUMBS_STATE = os.path.join(READY, "thumbs_pushed.json")


def push_thumbs():
    """2026-12-02 (Olly: "see a preview thumbnail of each reel ... the hook cover photo" on the Sales card Reel search):
    each posted Reel's cover, shrunk to 540px wide (~50 KB), sent to the Hub (KV img:reel-<id>, map reelthumbs). Only new ones."""
    import base64
    from PIL import Image
    try:
        done = set(json.load(open(THUMBS_STATE, encoding="utf-8")))
    except Exception:
        done = set()
    with lock:
        items = load()
    todo = [it for it in items if it["status"] == "posted" and it.get("media_url") and it["media_url"] not in done
            and os.path.exists(os.path.join(READY, it["id"] + ".mp4.cover.jpg"))]
    sent = 0
    for i in range(0, len(todo), 20):
        batch = {}
        for it in todo[i:i + 20]:
            im = Image.open(os.path.join(READY, it["id"] + ".mp4.cover.jpg")).convert("RGB")
            im.thumbnail((540, 960))
            buf = io.BytesIO()
            im.save(buf, "JPEG", quality=72, optimize=True)
            batch[it["media_url"]] = {"id": it["id"], "b64": base64.b64encode(buf.getvalue()).decode()}
        req = urllib.request.Request(HUB_URL + "?key=" + hub_key(), data=json.dumps({"thumbs": batch}).encode(),
                                     headers={"content-type": "application/json", **UA}, method="POST")
        urllib.request.urlopen(req, timeout=120).read()
        done |= set(batch)
        json.dump(sorted(done), open(THUMBS_STATE, "w", encoding="utf-8"))
        sent += len(batch)
    return sent


MIX_STATE = os.path.join(READY, "mix.json")


def remix():
    """Variation (Olly, 2026-11-19: two near-identical "life partner" Reels went out back to back). Once a new batch is
    fully booked, swap which booked Reel goes in which slot (reel_mix.plan) so neighbours differ in theme, hook opener,
    words and recording session. Days keep their numbers. Only Reels more than an hour away move, and only when
    there are Reels it hasn't mixed before. Moved ones go back through the normal poster path (approved + slot kept),
    which re-creates their GHL posts from the uploaded video and tells the Hub the new day."""
    import reel_mix
    with lock:
        items = load()
    if any(it["status"] in ("approved", "scheduling") for it in items):
        return 0   # still booking a batch: mix once it's all in
    now = gp.datetime.now(gp.timezone.utc)
    safe = (now + gp.timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    mov = [it["id"] for it in items if it["status"] == "scheduled" and it.get("slot", "") > safe]
    try:
        seen = set(json.load(open(MIX_STATE, encoding="utf-8")).get("ids", []))
    except Exception:
        seen = set()
    if not mov or set(mov) <= seen:
        return 0
    ctx = [it["id"] for it in sorted((it for it in items if it.get("slot") and it["slot"] <= safe and it["status"] != "post_failed"),
                                     key=lambda it: it["slot"])][-2:]
    moves = reel_mix.plan(items, mov, ctx)
    by_id = {it["id"]: it for it in items}
    done = []
    for rid in moves:
        left = gp.unschedule(by_id[rid])
        if left:   # part of it already went out or GHL refused: it stays where it is
            update(rid, ghl=left, post_error="Couldn't move it for variety: " + ", ".join(left))
        else:
            done.append(rid)
    if len(done) < len(moves):   # some stayed put: mix only the ones that came off, among their own slots
        moves = reel_mix.plan(items, done, [i for i in mov if i not in done] + ctx)
    for rid in done:
        old = by_id[rid]["slot"]
        update(rid, status="approved", slot=moves.get(rid, old), ghl={}, post_error="", mixed_from=old)
        print("mixed", rid, old, "->", moves.get(rid, old))
    json.dump({"ids": sorted(set(mov)), "at": now.isoformat(), "moved": len(done)}, open(MIX_STATE, "w", encoding="utf-8"))
    if done:
        pwake.set()
    return len(done)


def link_rids():
    """2026-12-07 (Olly: "7 Reels going out today instead of 6"): an upload matched before calendar Reels had ids carries
    no rid, and its calendar date had since moved, so the Hub couldn't find its stage and left it on the old day.
    Give every unposted upload without a rid the id of its calendar Reel (same hook, not taken by another upload,
    nearest date) and re-send its stage so the Hub shows the day it really goes out."""
    hub = hub_get(fresh=True)
    if not hub:
        return
    key = lambda t: re.sub(r"\s+", " ", (t or "").strip().lower())
    with lock:
        items = load()
    used = {it.get("rid") for it in items if it.get("rid")}
    for it in items:
        if it.get("rid") or not it.get("match") or it["status"] in ("posted", "failed", "queued", "editing"):
            continue
        want = it.get("cal") or it.get("date") or (it.get("slot") or "")[:10]
        cands = [r for r in hub.get("reels", []) if r.get("rid") and r["rid"] not in used and key(r["title"]) == key(it["match"])]
        if not cands:
            continue
        r = min(cands, key=lambda r: abs((date.fromisoformat(r["cal"]) - date.fromisoformat(want)).days) if want else 0)
        used.add(r["rid"])
        update(it["id"], rid=r["rid"], cal=r["cal"])
        it.update(rid=r["rid"], cal=r["cal"])
        stage = {"scheduled": "scheduled", "ready": "edited", "approved": "edited", "scheduling": "edited", "post_failed": "edited"}.get(it["status"])
        if stage:
            hub_stage(it["match"], stage, it.get("slot") if stage == "scheduled" else None, it=it)
        print("linked", it["id"], "to calendar Reel", r["rid"])


def poster():
    last_check = 0
    last_bal = 0
    while True:
        if time.time() - last_bal > 600:  # every 10 min: did Olly lower a day's Reel number in the Hub? (2026-11-08)
            last_bal = time.time()
            try:
                rebalance()
            except Exception as e:
                print("rebalance failed:", e)
            try:
                link_rids()   # uploads from before calendar ids: link them so the Hub shows the right day (2026-12-07)
            except Exception as e:
                print("link_rids failed:", e)
            try:
                remix()   # a new batch fully booked? mix it so neighbours differ (2026-11-19)
            except Exception as e:
                print("remix failed:", e)
            try:
                push_texts()   # posted Reels' transcripts -> Hub Reel search (2026-12-02)
            except Exception as e:
                print("push_texts failed:", e)
            try:
                push_thumbs()   # posted Reels' covers -> Sales card thumbnails (2026-12-02)
            except Exception as e:
                print("push_thumbs failed:", e)
        with lock:
            items = load()
            # soonest slot first (2026-11-11: a Reel due at 1am waited behind ones for Saturday; each upload is ~300 MB)
            job = min((it for it in items if it["status"] == "approved"), key=lambda it: it.get("slot") or "9", default=None)
            if job:
                job["status"] = "scheduling"
                save(items)
        if job:
            try:
                hub = hub_get(fresh=True) or {}
                counts = {}
                for r in hub.get("reels", []):
                    counts[r["date"]] = counts.get(r["date"], 0) + 1
                taken = taken_slots(items, job["id"])
                if not job.get("slot") and not job.get("far_ok"):
                    # 2026-12-01 (Olly): "if there's some random one that you're pushing 3 days down the line, just
                    # check with me". Hold it on the page; a second Approve books it anyway.
                    slot = gp.next_slot(taken, targets=hub.get("targets"), counts=counts)
                    today = (gp.datetime.now(gp.WH) - gp.timedelta(hours=6)).date()
                    # 2026-12-09 (Olly): distance alone is no reason to hold. Only hold when an earlier day still has
                    # room (fewer booked than its number, not a rest day): that's a Reel skipping ahead. If every day
                    # up to the slot is full, the slot IS the next one, however far out.
                    per = {}
                    for t in taken:
                        per[gp.day_of(t)] = per.get(gp.day_of(t), 0) + 1
                    tg = hub.get("targets") or {}
                    gap = any(0 < int(tg.get((today + gp.timedelta(days=i)).isoformat(), gp.MIN_A_DAY))
                              > per.get(today + gp.timedelta(days=i), 0)
                              for i in range(1, (gp.day_of(slot) - today).days))
                    if gap and (gp.day_of(slot) - today).days >= 3:
                        update(job["id"], status="ready", far_ok=True,
                               post_error=f"Not booked yet: the next free slot is {gp.nice_slot(slot)}, but an earlier day still has room. "
                                          "Check your calendar's day numbers, or tap Approve again to book it there.")
                        continue
                    job["slot"] = slot
                out = gp.schedule(job, os.path.join(READY, job["file"]), taken, hub.get("targets"), counts)
                update(job["id"], status="scheduled", post_error="", **out)
                hub_stage(job.get("match"), "scheduled", out.get("slot"), it=job)
            except Exception as e:
                update(job["id"], status="post_failed", post_error=str(e)[-500:], **getattr(e, "partial", {}))
            continue
        if time.time() - last_check > 600:  # every 10 min: did the scheduled ones go out?
            last_check = time.time()
            drop_posted_raws()   # 2026-12-07: posted Reels don't keep their raw upload
            now = gp.datetime.now(gp.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
            with lock:
                due = [it for it in load() if it["status"] == "scheduled" and it.get("slot", "9") <= now]
            for it in due:
                res = gp.check(it)
                sts = [s for s, _ in res.values()]
                if any(s in ("scheduled", "in_progress", "unknown", "") for s in sts):
                    continue
                ok = [k for k, (s, _) in res.items() if s == "published"]
                update(it["id"], status="posted" if ok else "post_failed", posted=time.time(),
                       results={k: s for k, (s, _) in res.items()}, links=it.get("_links", {}),
                       post_error="; ".join(f"{k}: {e or s}" for k, (s, e) in res.items() if s != "published"))
                if ok:
                    hub_stage(it.get("match"), "posted", it=it)
        pwake.wait(60)
        pwake.clear()


# ── Google Drive drop folder (Olly 2026-11-08: "upload stuff from anywhere") ─────────────────────────────────
# Videos saved from the phone into the Drive folder sync down to the laptop (Google Drive for desktop) and are
# moved into the inbox here, then edited exactly like a page upload. Approving still happens on the upload page.
# The folder path lives in reels\drive_folder.txt (one line); default G:\My Drive\Reel Upload.
VIDEO_EXT = (".mov", ".mp4", ".m4v", ".hevc")


def drive_folder():
    try:
        p = open(os.path.join(HERE, "drive_folder.txt"), encoding="utf-8").read().strip()
        if p:
            return p
    except OSError:
        pass
    return r"G:\My Drive\Reel Upload"


def drive_watch():
    seen = {}   # name -> size at the last look; a file is taken only once its size stops changing (sync finished)
    # Olly 2026-11-30 ("I don't think I uploaded them another time"): Google Drive for desktop sometimes puts a video
    # back as "IMG_5810 (1).MOV" a minute after we moved IMG_5810.MOV out (it hadn't finished its own sync). A copy
    # named "<name> (N)" with the same size as a video taken in the last 24 h is set aside in reels\drive-dupes\
    # (kept, not deleted) instead of being edited twice.
    taken = {}  # name -> (size, time) of videos moved in from Drive
    dupes = os.path.join(os.path.dirname(INBOX), "drive-dupes")
    while True:
        folder = drive_folder()
        try:
            names = [n for n in os.listdir(folder) if os.path.splitext(n)[1].lower() in VIDEO_EXT] if os.path.isdir(folder) else []
        except OSError:
            names = []
        for n in names:
            src = os.path.join(folder, n)
            try:
                size = os.path.getsize(src)
            except OSError:
                continue
            if size == 0 or seen.get(n) != size:
                seen[n] = size
                continue
            m = re.match(r"^(.*?) \(\d+\)(\.[^.]+)$", n)
            orig = taken.get(m.group(1) + m.group(2)) if m else None
            if orig and orig[0] == size and time.time() - orig[1] < 86400:
                try:
                    os.makedirs(dupes, exist_ok=True)
                    shutil.move(src, os.path.join(dupes, uuid.uuid4().hex[:6] + "-" + n))
                    print("drive copy set aside (same video as " + m.group(1) + m.group(2) + "):", n)
                except OSError as e:
                    print("drive copy set-aside failed:", n, e)
                seen.pop(n, None)
                continue
            rid = uuid.uuid4().hex[:12]
            raw = os.path.join(INBOX, rid + os.path.splitext(n)[1].lower())
            try:
                shutil.move(src, raw)
            except OSError as e:
                print("drive move failed:", rid, e)
                continue
            seen.pop(n, None)
            taken[n] = (size, time.time())
            with lock:
                items = load()
                items.append({"id": rid, "name": n, "raw": raw, "status": "queued", "uploaded": time.time(), "via": "drive"})
                save(items)
            wake.set()
        time.sleep(30)


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.168.0.1", 1))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


# ── One fixed link (Olly 2026-11-08): the Wi-Fi address changes, so the laptop tells the Hub where it is and
# https://hub.ollyhenson.com/api/track/upload forwards the phone here. Checked every 2 minutes, sent only on change.
def wifi_ip():
    ps = ("(Get-NetIPAddress -AddressFamily IPv4 -PrefixOrigin Dhcp | Where-Object { $_.InterfaceAlias -notmatch "
          "'Nord|OpenVPN|vEthernet|Bluetooth|Loopback' } | Select-Object -First 1).IPAddress")
    try:
        ip = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, timeout=20,
                            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).stdout.strip()
        if re.fullmatch(r"\d+\.\d+\.\d+\.\d+", ip):
            return ip
    except Exception:
        pass
    return lan_ip()


def report_ip():
    sent = ""
    while True:
        ip = wifi_ip()
        if ip and ip != sent and not ip.startswith("127."):
            try:
                req = urllib.request.Request("https://hub.ollyhenson.com/api/track/upload?key=" + hub_key(),
                                             data=json.dumps({"ip": ip}).encode(), method="POST",
                                             headers={"content-type": "application/json", **UA})
                urllib.request.urlopen(req, timeout=15).read()
                sent = ip
                print("address sent to the Hub:", ip)
            except Exception as e:
                print("address report failed:", e)
        time.sleep(120)


class Server(ThreadingHTTPServer):
    # On Windows the default reuse flag lets several copies share the port and answer at random.
    # Exclusive bind: a second copy fails at once instead.
    allow_reuse_address = False

    def server_bind(self):
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


if __name__ == "__main__":
    if sys.stderr is None:  # started hidden (pythonw): keep messages in a log file instead
        sys.stdout = sys.stderr = open(os.path.join(READY, "server.log"), "a", encoding="utf-8", buffering=1)
    try:
        srv = Server(("0.0.0.0", PORT), H)
    except OSError:
        sys.exit("\n  Reel Upload is already running in another window. Use that one (or close it first).\n")
    with lock:
        items = load()
        for it in items:
            if it["status"] == "editing":
                it["status"] = "queued"
            if it["status"] == "scheduling":
                it["status"] = "approved"
        save(items)
    threading.Thread(target=worker, daemon=True).start()
    threading.Thread(target=poster, daemon=True).start()
    threading.Thread(target=drive_watch, daemon=True).start()
    threading.Thread(target=report_ip, daemon=True).start()
    print(f"\n  Reel Upload is running.\n  On your phone (same Wi-Fi) open:  https://hub.ollyhenson.com/api/track/upload  (or http://{wifi_ip()}:{PORT})\n  Keep this window open. Close it to stop.\n")
    srv.serve_forever()
