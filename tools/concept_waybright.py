import json
D=json.load(open('data.json'))
D['cats']=[c for c in D['cats'] if c['slug']!='concepts']

def mark(cls='wb-mark',end='#F2A413'):
    return (f'<svg class="{cls}" viewBox="0 0 56 40" aria-hidden="true"><path d="M4 6L16 32L28 12L40 32L52 6" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
            '<circle cx="4" cy="6" r="3.2" fill="currentColor"/><circle cx="16" cy="32" r="3.2" fill="currentColor"/><circle cx="28" cy="12" r="3.2" fill="currentColor"/><circle cx="40" cy="32" r="3.2" fill="currentColor"/>'
            f'<circle cx="52" cy="6" r="4.6" fill="{end}"/></svg>')
def lock(cls=''):
    return f'<span class="wb-lock {cls}">{mark()}<span class="wb-word">waybright</span></span>'

logos=('<div class="wb-logos">'
 f'<figure class="rv"><div class="wb-tile t-navy">{lock()}</div><figcaption class="mono">Primary lockup, on Harbor Navy</figcaption></figure>'
 f'<figure class="rv"><div class="wb-tile t-chalk">{lock("ink")}</div><figcaption class="mono">Primary lockup, on Chalk</figcaption></figure>'
 f'<figure class="rv"><div class="wb-tile t-amber"><span class="wb-lock ink">{mark("wb-mark big","#10243D")}</span></div><figcaption class="mono">Mark only, on Signal Amber</figcaption></figure>'
 f'<figure class="rv"><div class="wb-tile t-mist"><span class="wb-lock ink">{mark("wb-mark app")}</span></div><figcaption class="mono">App icon and favicon use</figcaption></figure>'
 '</div>')

def card(cls,inner,label,ratio):
    return f'<figure class="rv wbf {cls}"><div class="wb-card" style="aspect-ratio:{ratio}">{inner}</div><figcaption class="mono">{label}</figcaption></figure>'

posts=('<div class="wb-row">'+
 card('p1',f'<div class="wbc-top"><span class="chip">Update · sample WB-1042</span></div><h4>Your container cleared customs.</h4><p>Arriving Thursday, around 2 pm. Nothing needed from you.</p><div class="route"><i></i><i></i><i class="on"></i><i class="off"></i></div><div class="wbc-foot">{lock("sm")}</div>','Social post 1 · Status update · 4:5','1080/1350')+
 card('p2',f'<div class="wbc-top"><span class="chip">Plain-words series</span></div><h4>Three questions every customer asks.</h4><ol><li>Where is it?</li><li>When will it arrive?</li><li>What do I need to do?</li></ol><div class="wbc-foot">{lock("sm")}</div>','Social post 2 · Educational · 4:5','1080/1350')+
 card('p3',f'<div class="wbc-top"><span class="chip">Carousel cover</span></div><h4>Stop forwarding carrier emails.</h4><p>Write one update. Send it once. Swipe for how.</p><div class="wbc-foot">{lock("sm")}<span class="arrow">→</span></div>','Social post 3 · Carousel cover · 4:5','1080/1350')+
 '</div>')

ads=('<div class="wb-row ads">'+
 card('a1',f'<div class="wbc-l"><h4>Customers ask where it is. Answer before they do.</h4><span class="cta">See a sample update</span></div><div class="wbc-r">{mark("wb-mark huge")}</div><div class="wbc-foot">{lock("sm")}</div>','Ad concept A · Feed or LinkedIn · 1.91:1','1200/628')+
 card('a2',f'<div class="wbc-l"><h4>Your carriers speak in codes. Waybright speaks plain.</h4><div class="vs"><span>ETD / ETA / POD</span><b>→</b><span>Leaves today. Arrives Friday. Signed for.</span></div></div><div class="wbc-foot">{lock("sm")}</div>','Ad concept B · Feed or LinkedIn · 1.91:1','1200/628')+
 card('a3',f'<h4>One clear update beats ten status calls.</h4><span class="cta">Try the sample workflow</span><div class="wbc-foot">{lock("sm")}</div>','Ad concept C · Square · 1:1','1/1')+
 '</div>')

app=('<figure class="rv wb-ui"><div class="ui"><div class="ui-bar"><span></span><span></span><span></span></div><div class="ui-body"><b>Shipment WB-1042 <small>sample data</small></b><div class="route big"><i></i><i></i><i class="on"></i><i class="off"></i></div><div class="msg"><span class="mono">Message to customer</span><p>Your container cleared customs this morning. It should reach your warehouse Thursday around 2 pm. Nothing is needed from you.</p></div></div></div><figcaption class="mono">Interface sketch: carrier data on one side, one plain message to the customer on the other</figcaption></figure>')

case={'facts':[
 ['Project','Waybright, a made-up brand for a portfolio piece'],
 ['Status','Concept project. It is not a real company or client, and the names, shipment numbers and examples are made up.'],
 ['My role','Brand strategy, naming, logo, color, type, voice, social and ad concepts'],
 ['Industry I chose','B2B software for small freight forwarders']],
 'sections':[
 ['Why I made this',['Most of my client work is already in this portfolio, but it is shaped by other people’s briefs. I wanted one project where every decision is mine, from who the brand is for to how a single sentence in an ad should sound.','I picked a B2B category on purpose. It is the kind of product that is hard to explain in a post, so clear words and a clear look do real work.']],
 ['The brief I set myself',['Waybright is a shipment-update tool for small freight forwarders, the companies that move other businesses’ goods and spend a lot of their day answering the question “where is my order?”. The software pulls tracking data from carriers and helps the forwarder send one clear message to their customer.','The goal for the brand: look dependable enough for a logistics buyer, and sound friendly enough that a forwarder’s own customers are glad to get the message.']],
 ['Audience',['Primary: operations managers and owners at forwarders with roughly 5 to 50 people. They are busy, practical and tired of tools that look like airline control rooms.','Secondary: those forwarders’ customers, usually small importers and shop owners. They never choose the software, but they read its messages, so the brand shows up in front of them too.']],
 ['Positioning',['Waybright is the clear layer between carriers and customers. It does not try to be a full logistics suite. It does one job, telling people where their shipment is, and does it in plain words.','Positioning line: “Know where it is. Say it clearly.”','Three brand pillars guide everything: clear (no jargon), calm (no alarm-red panic), dependable (specific, never vague).']],
 ['Naming',['“Waybright” joins a way, as in a route or waybill, with bright, as in clear. It is easy to say, easy to spell and short enough for a small app icon. I checked it only against a few quick web searches and found no obvious software company using it, but a real launch would need a proper trademark search.']],
 ['The logo',['The mark is a route drawn as a W: a line that travels through waypoints and ends on one amber dot, the place the shipment arrives. It reads as “W”, as a path and as a chart line, so it works for both software and logistics.','The wordmark is lowercase Space Grotesk. Lowercase keeps it friendly, and the geometric shapes match the mark.']],
 ['Visual direction',['Harbor Navy gives the dependable base, and Signal Amber is used sparingly for the one thing to look at, like the arrival dot. Route Teal supports it in diagrams. Layouts use lots of space, big plain headlines and a thin route line as the one repeating graphic.']],
 ['Social and ad concepts',['Social posts turn a shipment update into the post itself: short, specific and calm. Ads lead with the customer’s own question, then answer it. Nothing in them claims results, because this is a concept and there are none to claim.']],
 ['What I would test next',['If this were a live brand I would test two things first: whether the plain-words ad angle beats a feature-led one, and whether the sample-update call to action gets more clicks than a demo request. These are test ideas, not results.']],
 ]}

kit={'facts':[['Brand','Waybright (concept)'],['Tagline','Know where it is. Say it clearly.'],['Personality','Clear, calm, dependable'],['Contents','Logo, color, type, voice, social posts, ads, interface sketch']],
 'blocks':[
 {'type':'html','h':'Logo','p':['One mark, one wordmark and a few ways to use them. All logos on this page are original vector artwork made for this concept.'],'html':logos},
 {'type':'swatches','h':'Color','p':['A cool, practical base with one warm accent.'],'items':[
  {'hex':'#10243D','name':'Harbor Navy','role':'Primary: backgrounds, text, the logo'},
  {'hex':'#F2A413','name':'Signal Amber','role':'Accent: one focal point per layout'},
  {'hex':'#17868C','name':'Route Teal','role':'Support: lines, diagrams, links on light'},
  {'hex':'#EAF0F4','name':'Mist','role':'Light backgrounds and panels'},
  {'hex':'#5A6B7D','name':'Slate','role':'Secondary text'},
  {'hex':'#FFFFFF','name':'Chalk','role':'Logo on dark, cards'}]},
 {'type':'type','h':'Typography','p':['One family keeps the system simple, with a mono face for labels and data.'],'items':[
  {'role':'Headlines','font':'Space Grotesk Bold','css':"'Space Grotesk',sans-serif;font-weight:700;font-size:2rem;letter-spacing:-.02em",'sample':'Know where it is. Say it clearly.','note':'Tight spacing, short lines, sentence case.'},
  {'role':'Body','font':'Space Grotesk Regular','css':"'Space Grotesk',sans-serif;font-weight:400;font-size:1.1rem",'sample':'Your container cleared customs this morning and should reach you Thursday.','note':'Plain sentences with the key fact first.'},
  {'role':'Labels and data','font':'IBM Plex Mono','css':"'IBM Plex Mono',monospace;font-size:.9rem;letter-spacing:.06em;text-transform:uppercase",'sample':'Shipment WB-1042 · sample data','note':'Reference numbers, tags and captions.'}]},
 {'type':'rows','h':'Voice','p':['Say what happened, when it will happen and what the reader needs to do. In that order.'],'items':[
  ['Plain','“Arriving Thursday around 2 pm.” Not “ETA subject to carrier confirmation.”'],
  ['Calm','Say a delay is a delay and give the new time. No exclamation marks, no alarm.'],
  ['Specific','Name the day, the place and the next step. Never “soon” or “shortly”.'],
  ['Human','Write like a helpful colleague. Short sentences, “you” and “your”.']]},
 {'type':'html','h':'Social post concepts','p':['Three formats at 4:5. Each one is a complete post, not a template placeholder.'],'html':posts},
 {'type':'html','h':'Ad concepts','p':['Two landscape ads and one square. Each leads with the customer’s question or a plain-words contrast. No claims about results.'],'html':ads},
 {'type':'html','h':'Product interface sketch','p':['A rough screen to show how the brand carries into the product itself.'],'html':app},
 {'type':'rules','h':'Using the brand','do':['Use the white logo on navy and the navy logo on light colors.','Keep amber for one focal point per layout.','Lead with the plain-words headline, then the detail.','Leave clear space around the mark at least as wide as the end dot.'],'dont':['Stretch, outline or recolor the logo.','Use amber for body text.','Use red for alerts in marketing. Keep the tone calm.','Add claims, numbers or customer quotes that are not real.']}
 ]}

ITEM={'slug':'waybright','title':'Waybright (concept)','theme':'waybright','desc':'A made-up B2B brand for a shipment-update tool, built to show brand strategy and design: positioning, logo, color, type, voice, social posts and ads.','media':[{'t':'img','id':'/img/waybright-cover.svg'}],'cover':{'t':'img','id':'/img/waybright-cover.svg'},'badge':'Concept project · not a real client','links':[],'case':case,'kit':kit}
D['cats'].append({'slug':'concepts','title':'Concepts','intro':'Self-initiated projects. They are not client work, and they are labeled as concepts.','items':[ITEM]})
json.dump(D,open('data.json','w'),ensure_ascii=False,indent=1)
print('ok')
