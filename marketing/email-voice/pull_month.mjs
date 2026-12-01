import fs from "fs";
const S=process.argv[2];
const a=JSON.parse(fs.readFileSync(S+"/em.json")).filter(x=>x.status==="complete"&&!x.deleted&&x.delivered>0&&(x.updatedAt||"")>="2026-11-01");
const st=JSON.parse(fs.readFileSync(S+"/state.json")).state.emailCal;
const out=[];
for(const x of a){
  const html=await (await fetch(x.downloadUrl)).text();
  const txt=html.replace(/<style[\s\S]*?<\/style>/gi,"").replace(/<br\s*\/?>/gi,"\n").replace(/<\/(p|div|h\d|li|tr)>/gi,"\n").replace(/<[^>]+>/g,"").replace(/&nbsp;/g," ").replace(/&amp;/g,"&").replace(/&#39;|&rsquo;/g,"'").replace(/&quot;|&ldquo;|&rdquo;/g,'"').replace(/[ \t]+/g," ").split("\n").map(l=>l.trim()).join("\n").replace(/\n{3,}/g,"\n\n").trim();
  const date=x.name.match(/(\d+)\w\w of November/)?.[1];
  const d=date?`2026-11-${date.padStart(2,"0")}`:x.updatedAt.slice(0,10);
  const pitch=/^Pitch email/.test(x.name), pday=/pitch day/.test(x.name);
  const cal=st.find(e=>e.date===d&&(!!e.pitch===pitch))||st.find(e=>e.subject&&e.subject.toLowerCase()===x.subject.toLowerCase());
  out.push({date:d,subject:x.subject,kind:pitch?"pitch":pday?"daily(pitch day)":"daily",type:cal?.type||"?",delivered:x.delivered,open:Math.round(1000*x.opened/x.delivered)/10,clicked:x.clicked,words:txt.split(/\s+/).length,body:txt});
}
out.sort((p,q)=>p.date<q.date?-1:1);
fs.writeFileSync(S+"/nov_emails.json",JSON.stringify(out,null,1));
fs.writeFileSync(S+"/nov_emails.md",out.map(e=>`### ${e.date} | ${e.kind} | ${e.type} | "${e.subject}" | ${e.delivered} sent | ${e.open}% open | ${e.clicked} clicks | ${e.words} words\n\n${e.body}\n`).join("\n---\n\n"));
console.log(out.length, out.map(e=>e.date+" "+e.type+" "+e.words).join("\n"));
