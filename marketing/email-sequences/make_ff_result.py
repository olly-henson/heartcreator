# Creates the "Feeling Finder: result" email template in GHL (2026-11-16): the Day 0 result email in the Feeling Finder workflow,
# matching the results page (Emotional Resonance, Intellectualization). make_ff_result_resend.py = the one-off apology version.
# (Workflow step: Send Email -> template "Feeling Finder: result".)
# Run: python make_ff_result_resend.py [--dry]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_weekly_templates as mw

NAME = "Feeling Finder: result"
LINK = "https://ollyhenson.com/apply?utm_source=email&amp;utm_medium=feeling_finder_result&amp;utm_campaign=feeling_finder"
PARAS = [  # rewritten 2026-11-16 to match the new results page; 2026-12-04 belief wording (Olly approved preview)
    "Hey {{contact.first_name}},",
    "Here are your results from The Feeling Finder.",
    "The emotion you feel about love right now: <b>{{contact.ff_current_emotion}}</b>",
    "The emotion you'll feel with your life partner: <b>{{contact.ff_resonance}}</b>",
    "Right now you're below the line in the survival-based emotions.",
    "This is reflecting the deep subconscious belief you have right now that meeting someone to build your life with is not possible.",
    "This emotional state is what keeps you worrying, doubting and stressing about meeting someone and it's what keeps people single.",
    "It leads to what psychiatrists call <b>Intellectualization</b>, where you try to fix yourself and control the outcome, because right now love feels uncomfortable emotionally.",
    "As you've probably noticed this way of being doesn't create any results in your world.",
    "<b>How to change this:</b>",
    "When you choose to embody the emotions of the relationship that you want to be in every day (for you, this is {{contact.ff_resonance}}) you move out of intellectualization.",
    "You stop worrying, doubting and catastrophizing.",
    "You build the deep subconscious belief you need to meet someone special and build an amazing life together.",
    "This process is called <b>Emotional Resonance</b>.",
    "Knowing your emotion isn't enough. You have to embody it daily.",
    "If you'd like to use <b>Emotional Resonance</b> to build the belief you need to meet your perfect partner and build a life together, apply for The Heart Attractor Program ===&gt; <a href='%s' target='_blank'>here</a>" % LINK,
    "♥️ It's how I met my wife.",
    "Speak soon,",
    "Olly",
]


def main():
    page = mw.fill(mw.daily_html(), PARAS)
    if "--dry" in sys.argv:
        print("dry ok", len(page)); return
    have = {b["name"]: b["id"] for b in mw.gp.call("GET", "/emails/builder?locationId={loc}&limit=100").get("builders", [])}
    tid = have.get(NAME)
    if not tid:
        r = mw.gp.call("POST", "/emails/builder", {"locationId": mw.LOC, "type": "html", "name": NAME, "title": NAME, "builderVersion": "2", "updatedBy": mw.OLLY_USER})
        tid = r.get("id") or r.get("templateId") or (r.get("template") or {}).get("id")
        if not tid: sys.exit("create failed: " + str(r)[:300])
    r = mw.gp.call("POST", "/emails/builder/data", {"locationId": mw.LOC, "templateId": tid, "updatedBy": mw.OLLY_USER,
                   "html": page, "editorType": "html", "previewText": "", "isPlainText": False, "dnd": {"elements": [], "attrs": {}, "templateSettings": {}}})
    print("saved", NAME, tid, str(r)[:160])


if __name__ == "__main__":
    main()
