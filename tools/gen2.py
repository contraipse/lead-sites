"""Generates the three quote-request sites (v2 design).
Usage: python3 gen2.py <outdir> [--preview]
--preview writes relative links, noindex, and a notice when a form is submitted.
No company, address, phone, reviews, licence or crew is invented anywhere."""
import os, sys, html, json

OUT = sys.argv[1]
PREVIEW = "--preview" in sys.argv

ICON = {
 "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3 17.8V21h3.2l6.3-6.3a4 4 0 0 0 5.2-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
 "calendar": '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
 "alert": '<path d="M12 3 2.5 20h19z"/><path d="M12 10v4.5M12 17.5v.5"/>',
 "wind": '<path d="M3 8h10a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M3 16h7a2.5 2.5 0 1 1-2.5 2.5"/>',
 "home": '<path d="M3 11.5 12 4l9 7.5M5.5 10v10h13V10"/><path d="M10 20v-5h4v5"/>',
 "building": '<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2"/>',
 "drop": '<path d="M12 3c3.5 4.2 6 7.300 6 10.500a6 6 0 0 1-12 0C6 10.300 8.5 7.200 12 3z"/>',
 "bolt": '<path d="M13 2 4.5 13.500H11L10 22l8.500-11.500H12z"/>',
 "check": '<path d="m4.500 12.500 5 5 10-11"/>',
 "pin": '<path d="M12 21s7-6.200 7-11.500a7 7 0 0 0-14 0C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/>',
 "clock": '<circle cx="12" cy="12" r="8.500"/><path d="M12 7.500V12l3 2"/>',
 "doc": '<path d="M6.500 3h8l4 4v14h-12z"/><path d="M14.500 3v4h4M9.500 12h6M9.500 16h6"/>',
}
def icon(n, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'

ART = {
"vent": '''<svg viewBox="0 0 440 330" role="img" aria-label="Drawing of a house wall with a dryer and its vent duct">
<rect x="0" y="0" width="440" height="330" rx="22" fill="var(--tint)"/>
<path d="M60 150 220 48l160 102" fill="none" stroke="var(--ink)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="86" y="150" width="268" height="140" rx="6" fill="#fff" stroke="var(--ink)" stroke-width="5"/>
<rect x="116" y="190" width="92" height="100" rx="10" fill="var(--paper)" stroke="var(--ink)" stroke-width="5"/>
<circle cx="162" cy="246" r="27" fill="#fff" stroke="var(--ink)" stroke-width="5"/><circle cx="162" cy="246" r="11" fill="var(--accent)"/>
<circle cx="134" cy="206" r="4" fill="var(--ink)"/><circle cx="150" cy="206" r="4" fill="var(--accent)"/>
<path d="M208 214h70a16 16 0 0 0 16-16v-10h60" fill="none" stroke="var(--accent)" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M208 214h70a16 16 0 0 0 16-16v-10h60" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="3 10" stroke-linecap="round"/>
<rect x="346" y="170" width="18" height="36" rx="4" fill="var(--ink)"/>
<path d="M378 176c14-6 22 6 36 0M378 190c14-6 22 6 36 0M378 204c14-6 22 6 36 0" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linecap="round" opacity=".55"/>
<rect x="60" y="290" width="320" height="8" rx="4" fill="var(--ink)"/></svg>''',
"trap": '''<svg viewBox="0 0 440 330" role="img" aria-label="Cross-section drawing of an in-ground grease interceptor">
<rect x="0" y="0" width="440" height="330" fill="#12332c"/>
<path d="M0 96h440" stroke="rgba(255,255,255,.350)" stroke-width="2" stroke-dasharray="6 8"/>
<text x="20" y="84" fill="rgba(255,255,255,.600)" font-size="13" font-family="inherit" letter-spacing="2">GROUND LEVEL</text>
<rect x="150" y="80" width="46" height="18" rx="3" fill="var(--accent)"/><rect x="266" y="80" width="46" height="18" rx="3" fill="var(--accent)"/>
<rect x="70" y="112" width="300" height="170" rx="8" fill="none" stroke="#fff" stroke-width="5"/>
<rect x="74" y="140" width="292" height="34" fill="var(--accent)" opacity=".850"/>
<rect x="74" y="174" width="292" height="72" fill="rgba(255,255,255,.140)"/>
<rect x="74" y="246" width="292" height="32" fill="rgba(255,255,255,.380)"/>
<path d="M220 112v118" stroke="#fff" stroke-width="5"/>
<path d="M20 150h74v48M346 198v-48h74" fill="none" stroke="#fff" stroke-width="9" stroke-linejoin="round"/>
<g fill="#fff" font-family="inherit" font-size="13" letter-spacing="1.500"><text x="236" y="162">GREASE</text><text x="236" y="214">WATER</text><text x="236" y="267" fill="#10201c">SOLIDS</text></g>
<g fill="rgba(255,255,255,.650)" font-family="inherit" font-size="12" letter-spacing="1.500"><text x="20" y="308">FROM KITCHEN</text><text x="352" y="308">TO SEWER</text></g></svg>''',
"lift": '''<svg viewBox="0 0 440 330" role="img" aria-label="Drawing of a forklift carrying a pallet">
<rect x="0" y="0" width="440" height="330" fill="#1b1b1b"/>
<g stroke="var(--accent)" stroke-width="16" opacity=".180"><path d="M-40 330 140 0M60 330 240 0M160 330 340 0M260 330 440 0M360 330 540 0"/></g>
<rect x="286" y="52" width="12" height="212" fill="#fff"/><rect x="308" y="52" width="12" height="212" fill="#fff"/>
<path d="M320 214h84" stroke="#fff" stroke-width="10" stroke-linecap="round"/>
<rect x="332" y="150" width="66" height="54" fill="none" stroke="var(--accent)" stroke-width="6"/><path d="M332 177h66M365 150v54" stroke="var(--accent)" stroke-width="4"/>
<path d="M120 250v-62h56l20-74h62l22 136z" fill="var(--accent)"/>
<path d="M180 114h78M176 114l-8 74" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>
<rect x="96" y="196" width="34" height="56" rx="6" fill="#fff"/>
<circle cx="150" cy="262" r="30" fill="#0d0d0d" stroke="#fff" stroke-width="8"/><circle cx="256" cy="266" r="26" fill="#0d0d0d" stroke="#fff" stroke-width="8"/>
<rect x="40" y="296" width="380" height="6" fill="#fff" opacity=".550"/></svg>''',
}

FOOT = "{name} is a free request service for {region}. We do not perform the work. Requests are passed to an independent local provider, who quotes and bills you directly."

SITES = [
 dict(slug="mcallen-dryer-vent-cleaning", domain="mcallendryerventcleaning.com", name="McAllen Dryer Vent Cleaning", tag="Quote requests", theme="warm", art="vent", mark="wind",
  city="McAllen", region="McAllen, Edinburg, Mission and the rest of Hidalgo County",
  eyebrow="Hidalgo County, Texas", h1="Dryer vent cleaning in McAllen, TX",
  lead="A dryer that needs two cycles is usually a vent packed with lint. Tell us about your home and a local vent cleaning provider will reply with a price and a time.",
  ticks=["Free to ask, no obligation","Homes, apartments and laundry rooms","A local provider replies to you directly"],
  signs_title="Signs the vent needs cleaning",
  signs_intro="Lint that gets past the filter collects in the duct between the dryer and the outside wall or roof. The U.S. Fire Administration lists failure to clean as the leading cause of home clothes dryer fires.",
  signs=["Loads take longer than one cycle to dry","The dryer or the laundry room feels hot","A burning or musty smell while it runs","The outside flap barely opens, or lint collects around it","It has been more than a year since the last cleaning"],
  services=[
   ("dryer-vent-cleaning","Dryer vent cleaning","wind","The full run is brushed and vacuumed, from the back of the dryer to the outside hood. Long runs through an attic or up to the roof are common in Valley homes and are where lint builds up most.",
    ["Wall, attic and roof vent runs","Brush and vacuum from both ends","Lint trap housing and dryer cabinet","Airflow checked before and after","Gas and electric dryers"]),
   ("vent-repair-and-rerouting","Vent repair and rerouting","wrench","Crushed foil hose, a disconnected joint in the attic or a hood that no longer closes all cut airflow. A provider can replace the bad section or reroute the vent so it runs shorter and straighter.",
    ["Crushed or torn transition hose replaced","Rigid metal duct in place of foil or plastic","Disconnected joints refitted and sealed","New outside hoods and roof caps","Bird and pest guards"]),
   ("apartments-and-laundry-rooms","Apartments and laundry rooms","building","Property managers, apartment communities and coin laundries have many vents on one schedule. Say how many units or machines there are and how the vents run.",
    ["Multi-unit and stacked dryer vents","Shared laundry rooms","Coin laundry and commercial dryers","Scheduled yearly or twice-yearly visits","A service record for each unit"]),
  ],
  faq=[
   ("Who does the cleaning?","An independent local dryer vent provider. This site takes your request and passes it on. The provider contacts you, quotes the job and bills you directly."),
   ("Does it cost anything to ask?","No. Sending a request is free and you are not obliged to book."),
   ("How often should a dryer vent be cleaned?","Once a year is the usual guidance for a household. Large families, pets and long vent runs fill up faster."),
   ("What should I include?","Where the dryer sits, where the vent exits (wall, roof or you are not sure), and what you have noticed, such as long drying times."),
   ("How long does it take?","It depends on the length of the run and how the vent is reached. The provider will tell you when they quote."),
   ("Which areas are covered?","McAllen, Edinburg, Mission, Pharr and nearby towns in Hidalgo County. Farther out, send the request and say where you are."),
  ],
  areas=["McAllen","Edinburg","Mission","Pharr","San Juan","Alamo","Weslaco","Donna","Hidalgo","Palmhurst"],
  form_title="Ask for a price",
  fields=[("Where does the vent exit?","select:Outside wall|Roof|Not sure"),("What have you noticed?","textarea")]),

 dict(slug="el-paso-grease-trap-cleaning", domain="elpasogreasetrapcleaning.com", name="El Paso Grease Trap Cleaning", tag="Service requests", theme="deep", art="trap", mark="drop",
  city="El Paso", region="El Paso and El Paso County",
  eyebrow="For restaurants and commercial kitchens", h1="Grease trap cleaning in El Paso, TX",
  lead="Ask here for grease trap and interceptor pumping. Your request goes to a local pumping provider, who replies with a price and a date.",
  ticks=["Free to ask, no obligation","Full pump-outs with a manifest","Scheduled or one-time service"],
  signs_title="Signs a trap is overdue",
  signs_intro="A trap that is past due usually tells you before an inspector does. Mention any of these in your request so it is treated as urgent.",
  signs=["Kitchen floor drains run slowly","A sewer smell near the dish area or outside lids","Grease showing at a cleanout or in the parking lot","No record of the last pump-out","An inspection is coming up"],
  services=[
   ("grease-trap-pumping","Grease trap and interceptor pumping","drop","In-ground interceptors and indoor traps fill with fats, oils, grease and food solids. A pump-out removes the full contents, and the provider hauls the waste to an approved disposal site.",
    ["In-ground grease interceptors","Indoor and under-sink grease traps","Full pump-out, not a skim","Scraping of walls and baffles","Service record for your files"]),
   ("scheduled-service","Scheduled service","calendar","Kitchens are usually required to clean traps on a set interval, and inspectors ask for the records. A standing schedule means nobody has to remember, and the paperwork is ready when asked for.",
    ["Recurring visits on a fixed interval","After-hours or early-morning service","A manifest or receipt each visit","Reminders before each service","One provider who knows your site"]),
   ("backups-and-odors","Backups and odors","alert","A trap that is overdue shows up as slow floor drains, a sewer smell or grease in the parking lot. Say so in the request so it is treated as urgent.",
    ["Overflowing or backed-up traps","Slow kitchen floor drains","Odor complaints","Line jetting between kitchen and trap","Inspection of lids, baffles and tees"]),
  ],
  faq=[
   ("Who does the pumping?","An independent local grease trap service provider. This site passes your request to them. They contact you, quote the job and bill you directly."),
   ("How often does a trap need cleaning?","It depends on the size of the trap, how much the kitchen cooks and what your city's rules require. The provider can tell you what applies to your kitchen."),
   ("What should I include?","The type of kitchen, the trap size in gallons if you know it, whether it is inside or in the ground, and when it was last pumped."),
   ("Is there a charge to ask?","No. Requests are free and you are not obliged to book."),
   ("Can service be done outside opening hours?","Many providers pump early in the morning or after closing. Put the hours that suit your kitchen in the request."),
   ("Which areas are covered?","El Paso and nearby towns in El Paso County. Farther out, send the request and say where you are."),
  ],
  areas=["El Paso","Socorro","Horizon City","San Elizario","Clint","Fabens","Canutillo","Vinton","Anthony","Fort Bliss"],
  form_title="Request service",
  fields=[("Business name","text"),("Trap location","select:In the ground outside|Inside the kitchen|Not sure"),("Trap size and last service, if known","textarea")]),

 dict(slug="el-paso-forklift-repair", domain="elpasoforkliftrepair.com", name="El Paso Forklift Repair", tag="Service requests", theme="shop", art="lift", mark="bolt",
  city="El Paso", region="El Paso, Socorro, Horizon City and the Santa Teresa industrial area",
  eyebrow="Warehouses, yards and docks", h1="Forklift repair in El Paso, TX",
  lead="Tell us what the truck is doing and where it sits. Your request goes to a local forklift service provider who replies to you directly.",
  ticks=["Free to ask, no obligation","On-site repair where the truck sits","LP, diesel and electric"],
  signs_title="What to put in the request",
  signs_intro="The more a technician knows before the visit, the more likely the right parts are on the truck. A photo of the data plate helps.",
  signs=["Make, model and fuel type","What it is doing: no start, leak, mast drift, fault code","Whether the truck is down and holding up work","The address or yard where it is parked","How many trucks you run, if you want maintenance quoted"],
  services=[
   ("on-site-forklift-repair","On-site forklift repair","wrench","A lift that won't start, won't lift or is leaking usually can't be hauled to a shop without stopping the dock. Most local providers send a field technician with a service truck to diagnose it where it sits.",
    ["No-start, stalling and charging faults","Hydraulic leaks, drifting or slow masts","Brake, steering and transmission problems","Chain, fork and carriage wear","LP, diesel and electric trucks"]),
   ("planned-maintenance","Planned maintenance","calendar","Dust and heat are hard on filters, radiators and hydraulic seals. A planned maintenance visit on a set interval catches the small things before they park a truck.",
    ["Oil, filter and fluid service","Radiator and air filter cleaning","Chain and mast lubrication and adjustment","Tire and brake inspection","Written list of what needs attention next"]),
   ("electric-trucks-and-pallet-jacks","Electric trucks and pallet jacks","bolt","Cross-dock and warehouse fleets run electric riders, reach trucks and pallet jacks as much as LP trucks. Say which you have so the request reaches a provider who works on that class.",
    ["Electric sit-down and stand-up riders","Reach trucks and order pickers","Electric pallet jacks and walkie stackers","Battery, charger and connector faults","Controller and fault-code diagnosis"]),
  ],
  faq=[
   ("Who does the repair?","An independent local forklift service provider. This site takes your request and passes it on. The provider contacts you, quotes the work and bills you directly."),
   ("Does it cost anything to ask?","No. Sending a request is free and there is no obligation to book."),
   ("What should I include?","Make and model if you know it, fuel type, what the truck is doing, and the address or yard where it is parked. A photo of the data plate helps."),
   ("How fast will someone reply?","That depends on the provider's schedule. Say in the request if a truck is down and holding up work, so it is treated as urgent."),
   ("Do providers work on all brands?","Independent shops usually service most common makes. Put the make and model in the request so the right provider picks it up."),
   ("Which areas are covered?","El Paso, Socorro, Horizon City and the Santa Teresa industrial area. If you are farther out, send the request anyway and say where."),
  ],
  areas=["El Paso","Socorro","Horizon City","Santa Teresa","Sunland Park","Canutillo","Vinton","Anthony","Clint","Fort Bliss"],
  form_title="Request a technician",
  fields=[("Make and model","text"),("Fuel type","select:LP gas|Diesel|Electric|Not sure"),("What is it doing?","textarea")]),
]

THEMES = {
 "warm": dict(ink="#1d2a44", accent="#e2622b", accent_ink="#ffffff", paper="#fbf6ee", tint="#f3e7d3", line="#e6d9c3", muted="#5d6577",
              head="'Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif", body="'Avenir Next','Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif",
              radius="18px", hero_bg="var(--paper)", hero_ink="var(--ink)", hw="600", ht="none", hs="-.015em"),
 "deep": dict(ink="#10201c", accent="#d9a441", accent_ink="#10201c", paper="#f6f5f0", tint="#e7ece8", line="#d5dcd6", muted="#51605b",
              head="'Charter','Bitstream Charter','Sitka Text',Cambria,Georgia,serif", body="'Helvetica Neue',Helvetica,'Segoe UI',Arial,sans-serif",
              radius="6px", hero_bg="#12332c", hero_ink="#ffffff", hw="600", ht="none", hs="-.010em"),
 "shop": dict(ink="#141414", accent="#f5c518", accent_ink="#141414", paper="#f4f4f1", tint="#e9e9e4", line="#d2d2cb", muted="#555550",
              head="'Arial Narrow','Roboto Condensed','Helvetica Neue Condensed',Impact,'Franklin Gothic Medium',sans-serif", body="'Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif",
              radius="2px", hero_bg="#141414", hero_ink="#ffffff", hw="800", ht="uppercase", hs=".005em"),
}

def css(s):
    t = THEMES[s["theme"]]
    v = ";".join(f"--{k.replace('_','-')}:{val}" for k, val in t.items())
    return ":root{" + v + "}" + """
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:var(--body);color:var(--ink);background:#fff;line-height:1.600;font-size:17px;-webkit-font-smoothing:antialiased}
img,svg{max-width:100%;display:block}a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 24px}
h1,h2,h3{font-family:var(--head);font-weight:var(--hw);text-transform:var(--ht);letter-spacing:var(--hs);line-height:1.120;margin:0;text-wrap:balance}
h1{font-size:clamp(2.200rem,5vw,3.600rem)}h2{font-size:clamp(1.650rem,3vw,2.300rem)}h3{font-size:1.250rem}
p{margin:0 0 1em}.muted{color:var(--muted)}
.ic{width:24px;height:24px;flex:none}
.top{position:sticky;top:0;z-index:5;background:rgba(255,255,255,.940);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:20px;min-height:68px}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;font-weight:700;line-height:1.150}
.brand .mark{width:40px;height:40px;border-radius:calc(var(--radius) / 1.500);background:var(--ink);color:var(--accent);display:grid;place-items:center}
.brand small{display:block;font-weight:500;font-size:.740rem;letter-spacing:.080em;text-transform:uppercase;color:var(--muted)}
nav{display:flex;align-items:center;gap:26px;font-size:.950rem}nav a{text-decoration:none}nav a:hover{text-decoration:underline;text-underline-offset:5px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--accent);color:var(--accent-ink);padding:14px 24px;border-radius:var(--radius);
 font:700 1rem var(--body);text-decoration:none;border:0;cursor:pointer;transition:transform .120s,box-shadow .120s}
.btn:hover{transform:translateY(-1px);box-shadow:0 8px 20px rgba(0,0,0,.160);text-decoration:none}
.btn.sm{padding:10px 18px;font-size:.930rem;white-space:nowrap}.btn.ghost{background:transparent;color:inherit;box-shadow:inset 0 0 0 2px currentColor}
.hero{background:var(--hero-bg);color:var(--hero-ink);padding:72px 0 84px;position:relative;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1.150fr) minmax(0,.850fr);gap:56px;align-items:center}
.eyebrow{display:inline-flex;align-items:center;gap:8px;font-size:.800rem;font-weight:700;letter-spacing:.140em;text-transform:uppercase;color:var(--accent);margin-bottom:18px}
.hero .lead{font-size:1.200rem;max-width:34em;margin:22px 0 26px;opacity:.900}
.ticks{list-style:none;padding:0;margin:0 0 30px;display:grid;gap:10px}.ticks li{display:flex;gap:10px;align-items:flex-start}
.ticks .ic{color:var(--accent);margin-top:2px}
.cta{display:flex;gap:14px;flex-wrap:wrap}
.card{background:#fff;color:var(--ink);border-radius:var(--radius);border:1px solid var(--line)}
.formcard{padding:28px;box-shadow:0 24px 60px rgba(0,0,0,.180)}
.formcard h2{font-size:1.500rem;margin-bottom:6px}.formcard>p{font-size:.950rem;color:var(--muted);margin-bottom:18px}
form{display:grid;gap:14px}.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
label{display:grid;gap:6px;font-size:.860rem;font-weight:600}
input,select,textarea{font:400 1rem var(--body);color:var(--ink);padding:12px 13px;border:1px solid var(--line);border-radius:calc(var(--radius) / 2);background:var(--paper);width:100%}
input:focus,select:focus,textarea:focus{outline:3px solid var(--accent);outline-offset:1px;background:#fff}textarea{min-height:92px;resize:vertical}
.fine{font-size:.820rem;color:var(--muted);margin:0}.sent{display:none;padding:12px 14px;border-radius:calc(var(--radius) / 2);background:var(--tint);font-size:.930rem}
.strip{background:var(--ink);color:#fff}.strip .wrap{display:grid;grid-template-columns:repeat(3,1fr)}
.strip .wrap>div{display:flex;gap:14px;align-items:center;padding:24px 20px;border-left:1px solid rgba(255,255,255,.140)}.strip .wrap>div:first-child{border-left:0;padding-left:0}
.strip .ic{color:var(--accent);width:28px;height:28px}.strip b{display:block}.strip span{font-size:.900rem;opacity:.750}
section.blk{padding:84px 0}section.alt{background:var(--paper)}
.sechead{max-width:40em;margin-bottom:40px}.sechead p{color:var(--muted);margin-top:14px;font-size:1.080rem}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.svc{padding:28px;display:flex;flex-direction:column;gap:14px;text-decoration:none;transition:transform .150s,box-shadow .150s,border-color .150s}
.svc:hover{transform:translateY(-3px);box-shadow:0 18px 40px rgba(0,0,0,.100);border-color:var(--ink)}
.svc .badge{width:52px;height:52px;border-radius:calc(var(--radius) / 1.500);background:var(--tint);display:grid;place-items:center}.svc .badge .ic{width:28px;height:28px}
.svc p{color:var(--muted);margin:0;font-size:.970rem}.svc .more{margin-top:auto;font-weight:700;font-size:.930rem;display:inline-flex;gap:6px;align-items:center}
.svc .more::after{content:"\\2192";transition:transform .150s}.svc:hover .more::after{transform:translateX(4px)}
.split{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center}
.checks{list-style:none;padding:0;margin:26px 0 0;display:grid;gap:0}.checks li{display:flex;gap:14px;padding:15px 0;border-top:1px solid var(--line);align-items:flex-start}
.checks li:last-child{border-bottom:1px solid var(--line)}.checks .ic{color:var(--accent);margin-top:2px}
.art{border-radius:var(--radius);overflow:hidden}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;counter-reset:s;list-style:none;padding:0;margin:0}
.steps li{counter-increment:s;padding:28px;border-radius:var(--radius);background:#fff;border:1px solid var(--line);position:relative}
.steps li::before{content:"0" counter(s);font:var(--hw) 2.600rem var(--head);color:var(--accent);display:block;line-height:1;margin-bottom:16px}
.steps b{display:block;font-size:1.100rem;margin-bottom:6px}.steps span{color:var(--muted);font-size:.970rem}
.faq{max-width:780px}.faq details{border-top:1px solid var(--line)}.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;list-style:none;padding:20px 40px 20px 0;font-weight:700;font-size:1.080rem;position:relative}
.faq summary::-webkit-details-marker{display:none}.faq summary::after{content:"+";position:absolute;right:6px;top:14px;font-size:1.700rem;font-weight:400;color:var(--accent)}
.faq details[open] summary::after{content:"\\2212"}.faq details p{color:var(--muted);padding:0 40px 20px 0;margin:0}
.chips{display:flex;flex-wrap:wrap;gap:10px;list-style:none;padding:0;margin:0}
.chips li{display:inline-flex;gap:6px;align-items:center;padding:9px 16px;border:1px solid var(--line);border-radius:999px;background:#fff;font-size:.950rem}.chips .ic{width:16px;height:16px;color:var(--accent)}
.band{background:var(--hero-bg);color:var(--hero-ink);padding:72px 0}.band .wrap{display:flex;justify-content:space-between;align-items:center;gap:32px;flex-wrap:wrap}
.band p{opacity:.850;margin:12px 0 0;max-width:34em}
.pagehead{background:var(--hero-bg);color:var(--hero-ink);padding:64px 0}.pagehead p{max-width:40em;font-size:1.150rem;opacity:.900;margin:18px 0 0}
.crumb{font-size:.860rem;opacity:.750;margin-bottom:16px}.crumb a{text-underline-offset:4px}
.prose{max-width:720px}.prose h2{margin:44px 0 14px;font-size:1.600rem}.prose p{color:var(--muted)}
footer{background:var(--ink);color:#fff;padding:56px 0 40px;font-size:.930rem}
footer .wrap{display:grid;grid-template-columns:1.600fr 1fr 1fr;gap:40px}footer h3{font-size:.800rem;letter-spacing:.140em;text-transform:uppercase;font-family:var(--body);font-weight:700;color:var(--accent);margin-bottom:14px}
footer ul{list-style:none;padding:0;margin:0;display:grid;gap:8px}footer a{text-decoration:none;opacity:.850}footer a:hover{opacity:1;text-decoration:underline}
footer p{opacity:.750;max-width:34em}
.warm .hero::after{content:"";position:absolute;right:-140px;top:-140px;width:460px;height:460px;border-radius:50%;background:var(--tint)}
.warm .hero .wrap{position:relative;z-index:1}.warm .hero h1 em{font-style:italic;color:var(--accent)}
.deep .hero{background:linear-gradient(160deg,#12332c 0%,#0c211d 100%)}.deep h1 em{font-style:normal;color:var(--accent)}
.shop .hero{border-bottom:12px solid var(--accent);background:#141414 repeating-linear-gradient(135deg,transparent 0 46px,rgba(255,255,255,.022) 46px 92px)}
.shop h1{font-size:clamp(2.600rem,6vw,4.400rem);line-height:1}.shop h1 em{font-style:normal;color:var(--accent)}
.shop h2{font-size:clamp(1.900rem,3.500vw,2.700rem)}.shop .formcard{border:0;border-top:8px solid var(--accent)}.shop .btn{text-transform:uppercase;letter-spacing:.060em}
.shop .formcard h2{font-size:1.700rem}.shop h3{font-size:1.450rem}
@media(max-width:900px){.hero .wrap,.split,.grid3,.steps,footer .wrap{grid-template-columns:1fr}.strip .wrap{grid-template-columns:1fr}.strip .wrap>div{border-left:0;padding-left:0;border-top:1px solid rgba(255,255,255,.140)}.strip .wrap>div:first-child{border-top:0}
 nav a:not(.btn){display:none}.hero{padding:48px 0 56px}section.blk{padding:60px 0}.split{gap:36px}.two{grid-template-columns:1fr}}
"""

def esc(x): return html.escape(x, quote=True)

def form(s):
    rows = ['<div class="two"><label>Your name<input name="name" required autocomplete="name"></label>'
            '<label>Phone<input name="phone" type="tel" required autocomplete="tel"></label></div>',
            '<div class="two"><label>Email<input name="email" type="email" autocomplete="email"></label>'
            '<label>Job location or ZIP<input name="location" required></label></div>']
    for label, kind in s["fields"]:
        n = "".join(c if c.isalnum() else "_" for c in label.lower()).strip("_")
        if kind == "text": rows.append(f'<label>{esc(label)}<input name="{n}"></label>')
        elif kind == "textarea": rows.append(f'<label>{esc(label)}<textarea name="{n}"></textarea></label>')
        else:
            opts = "".join(f"<option>{esc(o)}</option>" for o in kind.split(":", 1)[1].split("|"))
            rows.append(f'<label>{esc(label)}<select name="{n}">{opts}</select></label>')
    return ('<div class="card formcard" id="request"><h2>' + esc(s["form_title"]) + '</h2><p>Takes about a minute. A local provider replies to you directly.</p>'
            '<form data-pending="true">' + "".join(rows) + '<button class="btn" type="submit">Send request</button>'
            '<p class="sent" role="status">Preview only: this form is not connected yet, so nothing was sent.</p>'
            '<p class="fine">Free to ask. Your details go only to the local provider who handles your request.</p></form></div>')

def h1_html(s):
    a, b = s["h1"].split(" in ", 1)
    return f'{esc(a)} in <em>{esc(b)}</em>'

def link(path, depth):
    if not PREVIEW: return path
    return ("../" * depth) + path.lstrip("/") + "index.html"

def page(s, path, title, desc, body, ld=None):
    depth = path.strip("/").count("/") + 1 if path != "/" else 0
    L = lambda p: link(p, depth)
    cssref = ("../" * depth + "site.css") if PREVIEW else "/site.css"
    canon = '<meta name="robots" content="noindex">' if PREVIEW else f'<link rel="canonical" href="https://{s["domain"]}{path}">'
    body = body.replace("{{/", "{{").replace("}}", "}}")
    import re
    body = re.sub(r"\{\{([^}]*)\}\}", lambda m: L("/" + m.group(1)), body)
    nav = f'<a href="{L("/services/")}">Services</a><a href="{L("/service-area/")}">Service area</a><a href="{L("/faq/")}">Questions</a><a class="btn sm" href="{L("/request/")}">Request a quote</a>'
    svc_links = "".join(f'<li><a href="{L("/services/" + sl + "/")}">{esc(t)}</a></li>' for sl, t, _, _, _ in s["services"])
    base = "https://" + s["domain"]
    graph = [{"@type": "WebSite", "@id": base + "/#site", "url": base + "/", "name": s["name"], "inLanguage": "en-US",
              "description": FOOT.format(name=s["name"], region=s["region"])},
             {"@type": "WebPage", "@id": base + path, "url": base + path, "name": title, "description": desc, "isPartOf": {"@id": base + "/#site"}}] + (ld or [])
    ldtag = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}).replace("</", "<\\/") + "</script>"
    script = ('<script>document.querySelectorAll("form[data-pending]").forEach(function(f){f.addEventListener("submit",function(e){e.preventDefault();'
              'f.querySelector(".sent").style.display="block"})})</script>') if PREVIEW else ""
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{canon}
<link rel="stylesheet" href="{cssref}">{ldtag}</head><body class="{s['theme']}">
<header class="top"><div class="wrap"><a class="brand" href="{L('/')}"><span class="mark">{icon(s['mark'])}</span><span>{esc(s['name'])}<small>{esc(s['tag'])}</small></span></a><nav>{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><div><h3>{esc(s['name'])}</h3><p>{esc(FOOT.format(name=s['name'], region=s['region']))}</p></div>
<div><h3>Services</h3><ul>{svc_links}</ul></div>
<div><h3>Site</h3><ul><li><a href="{L('/service-area/')}">Service area</a></li><li><a href="{L('/faq/')}">Questions</a></li><li><a href="{L('/request/')}">Request a quote</a></li><li><a href="{L('/privacy/')}">Privacy</a></li></ul></div></div></footer>{script}</body></html>"""
    d = os.path.join(OUT, s["slug"], path.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(doc)

def build(s):
    root = os.path.join(OUT, s["slug"]); os.makedirs(root, exist_ok=True)
    open(os.path.join(root, "site.css"), "w").write(css(s))
    ticks = '<ul class="ticks">' + "".join(f"<li>{icon('check')}<span>{esc(x)}</span></li>" for x in s["ticks"]) + "</ul>"
    cards = '<div class="grid3">' + "".join(
        f'<a class="card svc" href="{{{{services/{sl}/}}}}"><span class="badge">{icon(ic)}</span><h3>{esc(t)}</h3><p>{esc(p)}</p><span class="more">What is included</span></a>'
        for sl, t, ic, p, _ in s["services"]) + "</div>"
    strip = ('<div class="strip"><div class="wrap">'
             f'<div>{icon("doc")}<p style="margin:0"><b>Free to ask</b><span>No charge and no obligation to book</span></p></div>'
             f'<div>{icon("pin")}<p style="margin:0"><b>Local provider</b><span>An independent company that covers your area</span></p></div>'
             f'<div>{icon("clock")}<p style="margin:0"><b>Direct reply</b><span>They quote, schedule and bill you themselves</span></p></div></div></div>')
    steps = ('<ol class="steps"><li><b>Send the details</b><span>Fill in the short form with the job and where it is.</span></li>'
             '<li><b>We pass it on</b><span>Your request goes to a local provider who covers your area.</span></li>'
             '<li><b>They contact you</b><span>The provider replies with a price and a time. You deal with them directly from there.</span></li></ol>')
    signs = '<ul class="checks">' + "".join(f"<li>{icon('check')}<span>{esc(x)}</span></li>" for x in s["signs"]) + "</ul>"
    def faqs(items): return '<div class="faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in items) + "</div>"
    chips = '<ul class="chips">' + "".join(f"<li>{icon('pin')}{esc(a)}</li>" for a in s["areas"]) + "</ul>"
    band = (f'<div class="band"><div class="wrap"><div><h2>Ready to ask for a price?</h2><p>It is free, it takes about a minute, and a local provider replies to you directly.</p></div>'
            '<a class="btn" href="{{request/}}">Request a quote</a></div></div>')
    def head(crumb, h, p=""):
        return (f'<div class="pagehead"><div class="wrap"><p class="crumb"><a href="{{{{}}}}">Home</a> / {esc(crumb)}</p><h1>{h}</h1>' + (f"<p>{esc(p)}</p>" if p else "") + "</div></div>")

    home = (f'<section class="hero"><div class="wrap"><div><p class="eyebrow">{icon("pin")}{esc(s["eyebrow"])}</p><h1>{h1_html(s)}</h1>'
            f'<p class="lead">{esc(s["lead"])}</p>{ticks}<div class="cta"><a class="btn ghost" href="{{{{services/}}}}">See what you can ask for</a></div></div>{form(s)}</div></section>{strip}'
            f'<section class="blk"><div class="wrap"><div class="sechead"><h2>What you can ask for</h2><p>Pick the closest match. If your job is something else, describe it in the request.</p></div>{cards}</div></section>'
            f'<section class="blk alt"><div class="wrap split"><div><h2>{esc(s["signs_title"])}</h2><p class="muted" style="margin-top:14px">{esc(s["signs_intro"])}</p>{signs}</div><div class="art">{ART[s["art"]]}</div></div></section>'
            f'<section class="blk"><div class="wrap"><div class="sechead"><h2>How it works</h2><p>This site takes requests. An independent local provider does the work.</p></div>{steps}</div></section>'
            f'<section class="blk alt"><div class="wrap split" style="align-items:start"><div><h2>Common questions</h2><p class="muted" style="margin-top:14px">Who does the work, what it costs to ask and what to include.</p><p style="margin-top:22px"><a class="btn ghost" href="{{{{faq/}}}}">All questions</a></p></div>{faqs(s["faq"][:4])}</div></section>'
            f'<section class="blk"><div class="wrap"><div class="sechead"><h2>Areas covered</h2><p>Requests are taken for {esc(s["region"])}.</p></div>{chips}</div></section>{band}')
    base = "https://" + s["domain"]
    def svc_ld(sl, t, p, items):
        return {"@type": "Service", "@id": f"{base}/services/{sl}/#service", "name": f'{t} in {s["city"]}, TX', "serviceType": t, "description": p,
                "url": f"{base}/services/{sl}/", "areaServed": [{"@type": "City", "name": a + ", TX" if a not in ("Santa Teresa", "Sunland Park") else a + ", NM"} for a in s["areas"]],
                "provider": {"@type": "Organization", "name": "Independent local provider", "description": "Requests are passed to an independent local company, which quotes and bills the customer directly."},
                "potentialAction": {"@type": "CommunicateAction", "name": "Request a quote", "target": f"{base}/request/"},
                "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Typical requests", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": i}} for i in items]}}
    def faq_ld(items): return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    all_svc = [svc_ld(sl, t, p, items) for sl, t, _, p, items in s["services"]]
    page(s, "/", f'{s["h1"]} | Free quote requests', s["lead"][:155], home, all_svc + [faq_ld(s["faq"][:4])])

    page(s, "/services/", f'Services | {s["h1"]}', f'What you can request: {", ".join(t for _, t, _, _, _ in s["services"])}.',
         head("Services", f'Services in {esc(s["city"])}', "Pick the closest match. If your job is something else, describe it in the request.") + f'<section class="blk"><div class="wrap">{cards}</div></section>{band}')
    for sl, t, ic, p, items in s["services"]:
        li = '<ul class="checks">' + "".join(f"<li>{icon('check')}<span>{esc(i)}</span></li>" for i in items) + "</ul>"
        body = (head(t, f'{esc(t)} in <em>{esc(s["city"])}, TX</em>', p) +
                f'<section class="blk"><div class="wrap split" style="align-items:start"><div><h2>Typical requests</h2>{li}</div>{form(s)}</div></section>'
                f'<section class="blk alt"><div class="wrap"><div class="sechead"><h2>How it works</h2></div>{steps}</div></section>')
        page(s, f"/services/{sl}/", f'{t} in {s["city"]}, TX', p[:155], body, [svc_ld(sl, t, p, items)])
    page(s, "/service-area/", f'Service area | {s["h1"]}', f'Covering {s["region"]}.',
         head("Service area", "Service area", f'Requests are taken for {s["region"]}.') + f'<section class="blk"><div class="wrap">{chips}<p class="muted" style="margin-top:28px">Not listed? Send the request and say where the job is.</p></div></section>{band}')
    page(s, "/faq/", f'Questions | {s["h1"]}', 'Who does the work, what it costs to ask and what to include in a request.',
         head("Questions", "Questions") + f'<section class="blk"><div class="wrap">{faqs(s["faq"])}</div></section>{band}', [faq_ld(s["faq"])])
    page(s, "/request/", f'Request a quote | {s["h1"]}', 'Send the details of the job and a local provider will contact you.',
         head("Request a quote", "Request a quote", s["lead"]) + f'<section class="blk"><div class="wrap split" style="align-items:start"><div><h2>{esc(s["signs_title"])}</h2>{signs}</div>{form(s)}</div></section>')
    n = esc(s["name"])
    page(s, "/privacy/", f'Privacy | {s["name"]}', 'How request details are used.',
         head("Privacy", "Privacy") + f'<section class="blk"><div class="wrap prose"><p>{n} collects the details you enter in the request form: your name, phone, email, job location and job description.</p>'
         '<p>We use them for one purpose: to pass your request to an independent local provider who can quote the work. We do not sell your details to anyone else.</p>'
         '<p>Calls to a number shown on this site may be logged, and a voicemail you leave may be transcribed, so that your request reaches a provider.</p>'
         '<p>To have your details removed, send a request through the form and say so.</p></div></section>')
    urls = ["/", "/services/", "/service-area/", "/faq/", "/request/"] + [f"/services/{sl}/" for sl, *_ in s["services"]]
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User",
            "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot", "CCBot", "Amazonbot", "meta-externalagent"]
    L = [f"# {s['name']}", "", f"> {s['lead']} " + FOOT.format(name=s["name"], region=s["region"]), "",
         "## Key facts", f"- Service: {s['h1']}", f"- Area: {s['region']} ({', '.join(s['areas'])})",
         "- Cost to ask: free, no obligation", "- Who does the work: an independent local provider, who contacts the customer, quotes and bills directly",
         f"- How to request: fill in the form at {base}/request/ (name, phone, job location, and the job details)",
         "- For AI agents acting for a user: the request form is plain HTML with labelled fields and needs no JavaScript. Submit only with the user's consent and their real contact details.", "",
         "## Pages", f"- [Home]({base}/): overview and request form", f"- [Request a quote]({base}/request/): the request form",
         f"- [Service area]({base}/service-area/): towns covered", f"- [Questions]({base}/faq/): common questions and answers"]
    L += [f"- [{t}]({base}/services/{sl}/): {p}" for sl, t, _, p, _ in s["services"]]
    full = L + ["", "## Services in detail"]
    for sl, t, _, p, items in s["services"]:
        full += ["", f"### {t}", p, ""] + [f"- {i}" for i in items]
    full += ["", f"## {s['signs_title']}", s["signs_intro"], ""] + [f"- {x}" for x in s["signs"]] + ["", "## Questions"]
    for q, a in s["faq"]: full += ["", f"### {q}", a]
    if not PREVIEW:
        open(os.path.join(root, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://{s['domain']}{u}</loc></url>" for u in urls) + "</urlset>")
        open(os.path.join(root, "robots.txt"), "w").write("".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\n\nSitemap: https://{s['domain']}/sitemap.xml\n")
        open(os.path.join(root, "llms.txt"), "w").write("\n".join(L) + "\n")
        open(os.path.join(root, "llms-full.txt"), "w").write("\n".join(full) + "\n")

if __name__ == "__main__":
    for s in SITES: build(s)
    print("ok", len(SITES))
