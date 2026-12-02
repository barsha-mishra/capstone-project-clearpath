# Personal first-arrival and settlement checklist (no AI: fixed rules from official sources)
# Every step is only shown if it applies to the person's situation.

PURPOSES = [
    "🧳 Travel / visit (up to 90 days)",
    "🎓 Study at university",
    "💼 Work (I have a job offer)",
    "🔍 Job search (Opportunity Card)",
    "🏡 Settle permanently in Germany",
]
EU = "EU / EEA / Switzerland"
VISA_FREE = "Visa-free: USA, UK, Canada, Japan, Australia, New Zealand, South Korea, Israel"
NEEDS_VISA = "Needs a visa (e.g. India, China, Turkey, Nigeria)"
CITIZENSHIPS = [EU, VISA_FREE, NEEDS_VISA]
FAMILIES = ["Single", "With partner / spouse", "With partner and children", "Single parent with children"]

# Settling permanently: the person's visa / residence permit
NEW_HERE = "No, I am coming for the first time"
LIVE_HERE = "Yes, I already live in Germany"
PATHS = [
    "EU Blue Card (work)",
    "Skilled worker (work)",
    "Study",
    "Opportunity Card (job search)",
    "Family reunification",
    "Other residence permit",
]
YEARS = ["Less than 2 years", "2 to 5 years", "5 years or more"]
JOINING = ["A German citizen", "A skilled worker or EU Blue Card holder", "Someone with another residence permit"]

CITIES = sorted([
    "Aachen", "Augsburg", "Berlin", "Bielefeld", "Bochum", "Bonn", "Braunschweig", "Bremen", "Chemnitz",
    "Cologne (Köln)", "Darmstadt", "Dortmund", "Dresden", "Duisburg", "Düsseldorf", "Erfurt", "Erlangen",
    "Essen", "Frankfurt am Main", "Freiburg", "Gelsenkirchen", "Göttingen", "Halle (Saale)", "Hamburg",
    "Hanover (Hannover)", "Heidelberg", "Jena", "Karlsruhe", "Kassel", "Kiel", "Konstanz", "Krefeld",
    "Leipzig", "Lübeck", "Magdeburg", "Mainz", "Mannheim", "Mönchengladbach", "Munich (München)",
    "Münster", "Nuremberg (Nürnberg)", "Oberhausen", "Paderborn", "Potsdam", "Regensburg", "Rostock",
    "Saarbrücken", "Stuttgart", "Tübingen", "Ulm", "Wiesbaden", "Wuppertal", "Würzburg",
]) + ["Other"]

# Airport: (route into the city, official website, city names that count as "the same city")
AIRPORTS = {
    "Frankfurt (FRA)": ("S8 or S9 to Frankfurt Hauptbahnhof (about 15 min). Long-distance trains leave from the airport's own long-distance station.", "https://www.frankfurt-airport.com", ["frankfurt"]),
    "Munich (MUC)": ("S1 or S8 to München Hauptbahnhof (about 40 min).", "https://www.munich-airport.com", ["munich", "münchen", "muenchen"]),
    "Berlin (BER)": ("FEX Airport Express to Berlin Hauptbahnhof, or S9 / S45 into the city.", "https://ber.berlin-airport.de", ["berlin"]),
    "Düsseldorf (DUS)": ("SkyTrain to the station Düsseldorf Flughafen, then a train or S-Bahn to Düsseldorf Hauptbahnhof.", "https://www.dus.com", ["düsseldorf", "duesseldorf", "dusseldorf"]),
    "Hamburg (HAM)": ("S1 to Hamburg Hauptbahnhof (about 25 min).", "https://www.hamburg-airport.de", ["hamburg"]),
    "Cologne/Bonn (CGN)": ("S19 or S13 to Köln Hauptbahnhof (about 15 min).", "https://www.koeln-bonn-airport.de", ["cologne", "köln", "koeln", "bonn"]),
    "Stuttgart (STR)": ("S2 or S3 to Stuttgart Hauptbahnhof (about 30 min).", "https://www.stuttgart-airport.com", ["stuttgart"]),
    "Hanover (HAJ)": ("S5 to Hannover Hauptbahnhof (about 20 min).", "https://www.hannover-airport.de", ["hanover", "hannover"]),
    "Nuremberg (NUE)": ("U2 underground to Nürnberg Hauptbahnhof (about 15 min).", "https://www.airport-nuernberg.de", ["nuremberg", "nürnberg", "nuernberg"]),
    "Leipzig/Halle (LEJ)": ("S-Bahn to Leipzig Hauptbahnhof or Halle. The airport also has a long-distance train station.", "https://www.mdf-ag.com", ["leipzig", "halle"]),
    "Dresden (DRS)": ("S2 to Dresden Hauptbahnhof (about 25 min).", "https://www.dresden-airport.de", ["dresden"]),
    "Bremen (BRE)": ("Tram line 6 to Bremen Hauptbahnhof (about 15 min).", "https://www.bremen-airport.com", ["bremen"]),
    "Dortmund (DTM)": ("Airport express bus to Dortmund Hauptbahnhof, or shuttle bus to the station Holzwickede.", "https://www.dortmund-airport.de", ["dortmund"]),
    "Münster/Osnabrück (FMO)": ("Express bus to Münster Hauptbahnhof.", "https://www.fmo.de", ["münster", "muenster", "munster", "osnabrück", "osnabrueck"]),
    "Karlsruhe/Baden-Baden (FKB)": ("Bus to the train station Baden-Baden, then trains to Karlsruhe and other cities.", "https://www.baden-airpark.de", ["karlsruhe", "baden-baden"]),
    "Other airport": ("Check the airport's website for buses and trains to the nearest main station (Hauptbahnhof).", "https://www.bahn.de", []),
}

MIG = "https://www.make-it-in-germany.com"
AA = "https://www.auswaertiges-amt.de"
BAMF = "https://www.bamf.de"
BMG17 = "https://www.gesetze-im-internet.de/bmg/__17.html"
SETTLE = f"{MIG}/en/visa-residence/living-permanently/settlement-permit"
FAMILY_SRC = f"{MIG}/en/visa-residence/family-reunification"
CITIZEN_SRC = "https://www.bamf.de/EN/Themen/Einbuergerung/einbuergerung-node.html"


def clean_city(city):
    """'Munich (München)' -> 'Munich'; 'Halle (Saale)' stays readable for the map search."""
    if city.startswith("Halle"):
        return "Halle (Saale)"
    return city.split(" (")[0].strip()


def step(title, detail, source):
    return {"title": title, "detail": detail, "source": source}


def build_checklist(purpose, citizenship, family, airport, city, path=None, where=NEW_HERE, joining=None, years=None):
    eu = citizenship == EU
    visa_free = citizenship == VISA_FREE
    settle = purpose.startswith("🏡")
    already_here = settle and where == LIVE_HERE
    partner = family != "Single"
    children = "children" in family
    five_plus = already_here and years == "5 years or more"
    two_plus = already_here and years in ("2 to 5 years", "5 years or more")

    # Which kind of stay: travel / study / work / search / family / other
    if purpose.startswith("🧳"):
        mode = "travel"
    elif purpose.startswith("🎓"):
        mode = "study"
    elif purpose.startswith("💼"):
        mode = "work"
    elif purpose.startswith("🔍"):
        mode = "search"
    else:
        mode = {"EU Blue Card (work)": "work", "Skilled worker (work)": "work", "Study": "study",
                "Opportunity Card (job search)": "search", "Family reunification": "family"}.get(path, "other")
    trip = mode == "travel"
    sections = []
    s1 = "Stage 1 – Arrive: " if settle else ""

    # ---------- 1. At the airport (new arrivals only) ----------
    if not already_here:
        if eu:
            docs = [step("Valid ID card or passport", "As an EU / EEA / Swiss citizen, your national ID card is enough.", AA)]
        else:
            docs = [step("Valid passport", "Check that it is valid for your whole stay.", AA)]
            if trip and visa_free:
                docs.append(step("No visa needed", "Your country can visit Germany for up to 90 days without a visa.", AA))
            elif trip:
                docs.append(step("Schengen visa (required)", "Also called visitor or tourist visa. Apply at the German embassy or visa centre in your country before you travel.", AA))
            elif visa_free:
                docs.append(step("No visa needed to enter", "You can enter without a visa and apply for your residence permit in Germany within 90 days.", AA))
            else:
                kind = {"study": "for study", "work": "for work", "search": "for job search (Opportunity Card)",
                        "family": "for family reunification", "other": "for your purpose"}[mode]
                docs.append(step(f"National visa (D visa) {kind} – required",
                                 "The D visa is for long stays (more than 90 days). Apply at the German embassy or visa centre before you travel.", AA))

        if trip:
            docs.append(step("Proof of your trip", "Return ticket, where you will stay and enough money.", AA))
            if eu:
                docs.append(step("European Health Insurance Card (EHIC)", "It covers necessary medical care during your visit. You get it from your health insurance at home.", "https://www.bundesgesundheitsministerium.de"))
            elif visa_free:
                docs.append(step("Travel health insurance (recommended)", "Not required to enter, but strongly recommended: medical care in Germany can be expensive without it.", AA))
            else:
                docs.append(step("Travel health insurance (required for your visa)", "You need it to get your visa. It must cover at least 30,000 € of medical costs: this is the most the insurance pays if you get sick, not the price you pay. Carry a copy, because the border police may ask for it.", AA))
        elif mode == "study":
            docs.append(step("Study documents", "University admission letter" + (" and proof that you can pay your living costs (e.g. blocked account)." if not eu else "."), MIG))
        elif mode == "work":
            docs.append(step("Work documents", "Employment contract or job offer, and your degree or qualification documents.", MIG))
        elif mode == "search":
            docs.append(step("Job search documents", "Proof that you can pay your living costs and your qualification documents.", MIG))
        elif mode == "family" and not eu:
            if joining == "A skilled worker or EU Blue Card holder":
                docs.append(step("Family reunification documents", "Marriage certificate and your partner's residence permit. No German certificate is needed when you join a skilled worker.", FAMILY_SRC))
            else:
                docs.append(step("Family reunification documents", "Marriage certificate and a German A1 certificate (basic German, e.g. Start Deutsch 1). Both partners must be at least 18.", FAMILY_SRC))

        if partner:
            what = ("Your children's birth certificates" if family == "Single parent with children"
                    else "Marriage certificate and your children's birth certificates" if children
                    else "Marriage certificate")
            if trip:
                docs.append(step("Documents for your family", "Every family member needs their own passport" + (" and visa." if citizenship == NEEDS_VISA else "."), AA))
            else:
                docs.append(step("Family documents", f"{what} (originals, often with an official translation). You need them to register.", AA))

        if not eu:
            docs.append(step("Declare cash of 10,000 € or more", "If you bring 10,000 € or more in cash, declare it at customs.", "https://www.zoll.de"))
        sections.append((f"🧳 {s1}Have this with you at the airport", docs))

        # ---------- 2. From the airport ----------
        route, site, same_city = AIRPORTS[airport]
        travel = [step(f"From {airport} into the city", route, site)]
        if city and not any(alias in city.lower() for alias in same_city):
            travel.append(step(f"On to {city}", f"Take a train to {city} from the airport station or the main station. Plan your trip at bahn.de.", "https://www.bahn.de"))
        sections.append(("🚆 From the airport to your city", travel))

        # ---------- 3. Registration (longer stays only) ----------
        if not trip:
            who = "yourself and every family member who lives with you" if partner else "yourself"
            sections.append(("🏠 First 2 weeks: register your address (Anmeldung)", [
                step("1. Book an appointment at the Bürgeramt", "In most cities you book online on the city's website. See the nearest offices below.", BMG17),
                step("2. Get the Wohnungsgeberbestätigung", "Your landlord must give you this confirmation that you moved in.", "https://www.gesetze-im-internet.de/bmg/__19.html"),
                step("3. Go within 2 weeks of moving in", f"Register {who}. Bring your " + ("ID card" if eu else "passport")
                     + ", the landlord confirmation" + (" and your family documents." if partner else "."), BMG17),
                step("4. Keep your Meldebescheinigung", "This proof of registration is needed for your bank" + ("" if eu else ", residence permit")
                     + " and more. Your tax ID then comes by post.", "https://www.bzst.de"),
            ]))

            # ---------- 4. First month ----------
            insurance = {
                "study": "Students usually take public student health insurance. You need it to enrol at university.",
                "work": "Your employer registers you with a health insurance. It is paid through your salary.",
                "search": "You must have your own health insurance while you look for a job.",
                "family": "Take out German health insurance after you arrive. You can often join your partner's public family insurance.",
                "other": "Health insurance is compulsory for everyone living in Germany.",
            }[mode]
            first_month = [
                step("Health insurance", insurance, "https://www.bundesgesundheitsministerium.de"),
                step("Open a bank account", "Everyone living legally in the EU has the right to a basic account (Basiskonto).", "https://www.gesetze-im-internet.de/zkg/"),
                step("Broadcasting fee (Rundfunkbeitrag)", "Every household pays one fee. In a shared flat, you share it.", "https://www.rundfunkbeitrag.de"),
            ]
            if mode == "study":
                first_month.append(step("Enrol at your university", "Bring your admission letter and proof of health insurance.", "https://www.study-in-germany.de"))
            if eu:
                first_month.append(step("Learn German", "Courses at the adult education centre (Volkshochschule) or an integration course if places are free.", BAMF))
            else:
                first_month.append(step("Integration course and free advice", "Integration courses teach German. Free migration advice: MBE.", BAMF))
            sections.append(("📋 First month", first_month))

    # ---------- 5. Stay legal / residence permit ----------
    legal = []
    if eu:
        if not trip:
            legal.append(step("No residence permit needed", "As an EU / EEA / Swiss citizen you can live, work and study in Germany. Registering your address is enough.", "https://www.gesetze-im-internet.de/freiz_gg_eu_2004/"))
    elif trip:
        legal += [
            step("Stay at most 90 days in any 180 days", "This is the rule for short stays in the Schengen area.", AA),
            step("Do not work", "A short-stay visit does not allow you to work.", AA),
        ]
    else:
        if not already_here:
            deadline = "within 90 days of arriving" if visa_free else "BEFORE your D visa ends"
            permit_name = "residence permit for family reunification" if mode == "family" else "residence permit"
            legal.append(step(f"Apply for your {permit_name} in time", f"Book an appointment at the Ausländerbehörde and apply {deadline}.", BAMF))
        if mode == "study":
            legal += [
                step("Work only within your limit", "Students may work 140 full days or 280 half days per year.", f"{MIG}/en/study-vocational-training/studying-in-germany/work"),
                step("After your degree", "You can get a residence permit to look for a job for up to 18 months.", MIG),
            ]
        elif mode == "work":
            legal.append(step("Work only in the job your permit allows", "Your permit is linked to your job. Ask the Ausländerbehörde before you change jobs.", MIG))
        elif mode == "search":
            legal += [
                step("Your Opportunity Card is valid for up to 1 year", "Use it to look for a qualified job.", f"{MIG}/en/visa-residence/opportunity-card/job-search"),
                step("Work limits while you search", "Part-time jobs up to 20 hours a week, and job trials of up to 2 weeks per employer.", f"{MIG}/en/visa-residence/opportunity-card/job-search"),
                step("Found a job?", "Apply for a residence permit for work before your Opportunity Card ends.", MIG),
            ]
        elif mode == "family":
            legal.append(step("You can work", "As soon as you have the residence permit for family reunification, you may work in Germany.", FAMILY_SRC))
        legal.append(step("Extend before it ends", "Apply to extend or change your permit before it expires. Tell the Ausländerbehörde about a new address or job.", BAMF))
    if legal:
        title = "🛂 Stage 2 – Your residence permit" if settle else "🛂 Stay legal in Germany"
        sections.append((title, legal))

    # ---------- 6. Settlement permit (settle only) ----------
    if settle:
        if eu:
            if five_plus:
                settlement = [step("✅ You already have the permanent right of residence", "After 5 years of legal stay it comes automatically, with no German test needed. You can apply directly at the Ausländerbehörde for the certificate (Bescheinigung über das Daueraufenthaltsrecht) as proof.", "https://www.gesetze-im-internet.de/freiz_gg_eu_2004/__4a.html")]
            else:
                settlement = [step("Permanent right of residence", "After 5 years of legal stay in Germany, you get it automatically, with no German test needed. You can then apply directly at the Ausländerbehörde for the certificate (Bescheinigung über das Daueraufenthaltsrecht) as proof.", "https://www.gesetze-im-internet.de/freiz_gg_eu_2004/__4a.html")]
        elif path == "EU Blue Card (work)":
            settlement = [step("Settlement permit with an EU Blue Card", "After 27 months of work with basic German (A1), or 21 months with German B1, with pension contributions.", SETTLE)]
        elif path == "Skilled worker (work)":
            settlement = [step("Settlement permit as a skilled worker", "After 3 years of work as a skilled worker (2 years if you studied or trained in Germany), with pension contributions.", BAMF)]
        elif path == "Study":
            settlement = [
                step("After your degree: find a job", "You have up to 18 months to find a job that fits your degree.", MIG),
                step("Settlement permit after your German degree", "After 2 years of work as a skilled worker, with pension contributions and German B1.", BAMF),
            ]
        elif path == "Opportunity Card (job search)":
            settlement = [
                step("First: find a qualified job", "Change to a skilled worker permit or an EU Blue Card.", MIG),
                step("Then: settlement permit", "Usually after 3 years as a skilled worker, or after 21–27 months with an EU Blue Card.", SETTLE),
            ]
        elif path == "Family reunification":
            if joining == "A German citizen":
                detail = "If you are married to a German citizen and live together, usually after 3 years, with basic German."
            else:
                detail = "Usually after 5 years with a residence permit, with secure income, health insurance and German skills."
            settlement = [step("Settlement permit for family members", detail, FAMILY_SRC)]
        else:
            settlement = [step("Settlement permit", "Usually after 5 years. Typical conditions: German B1, the 'Leben in Deutschland' test, secure income and enough living space.", BAMF)]
        if not eu and already_here:
            qualifies = (
                (five_plus and path not in ("Study", "Opportunity Card (job search)"))
                or (two_plus and path in ("EU Blue Card (work)", "Skilled worker (work)"))
                or (two_plus and path == "Family reunification" and joining == "A German citizen")
            )
            if qualifies:
                settlement.insert(0, step("✅ You may already qualify", "With your time in Germany, you may already meet the time rule for a settlement permit. Check the other conditions below.", SETTLE))
        if not eu:
            settlement.append(step("Apply at the Ausländerbehörde", "Book an appointment and bring proof of your work, pension contributions and German level.", BAMF))
        sections.append(("🏡 Stage 3 – Permanent residence", settlement))

        # ---------- 7. German citizenship (settle only) ----------
        temporary = path in ("Study", "Opportunity Card (job search)")
        can_apply_now = five_plus and (eu or not temporary)
        citizen = []
        if five_plus and not eu and temporary:
            citizen.append(step("First: a work permit or permanent residence",
                                "A study or job-search permit is temporary. Change to a work permit or settlement permit first, then you can apply for citizenship.", CITIZEN_SRC))
        citizen += [
            step("✅ You may apply now" if can_apply_now else "After 5 years of legal stay",
                 "With 5 years of legal stay, you can apply for German citizenship (Einbürgerung) at the naturalisation office of your city, if you meet the conditions below."
                 if can_apply_now else "You can apply for German citizenship (Einbürgerung) at the naturalisation office of your city.", CITIZEN_SRC),
            step("Conditions", "German at level B1, the naturalisation test, your own income without social benefits, no serious crimes, and commitment to Germany's democratic order.", CITIZEN_SRC),
        ]
        if eu:
            citizen.append(step("Dual citizenship", "Germany allows it, so you can usually keep your EU citizenship.", CITIZEN_SRC))
        else:
            citizen.append(step("Dual citizenship", "Germany allows it. Check whether your home country allows it too. India, for example, does not, but you can apply for an OCI card.", CITIZEN_SRC))
        if children:
            citizen.append(step("Children born in Germany", "They usually become German at birth if a parent has lived legally in Germany for 5 years with a permanent right of residence.", "https://www.gesetze-im-internet.de/stag/__4.html"))
        sections.append(("🏛️ Stage 4 – German citizenship", citizen))

    # ---------- 8. Family (longer stays, new or already here) ----------
    if partner and not trip:
        family_steps = []
        if not already_here:
            family_steps.append(step("Register everyone together", "Your family members are registered at the same Bürgeramt appointment.", BMG17))
            if not eu and mode != "family":
                family_steps.append(step("Your family needs their own permits", "Each family member needs their own visa (family reunification) or residence permit.", FAMILY_SRC))
        if children:
            family_steps += [
                step("Child benefit (Kindergeld)", "Apply at the Familienkasse." + ("" if eu else " Whether you get it depends on your residence permit."), "https://www.arbeitsagentur.de/familie-und-kinder"),
                step("Kita place", "Children have a legal right to a Kita place from age 1. Apply early at your city.", "https://www.gesetze-im-internet.de/sgb_8/__24.html"),
                step("School is compulsory", "Register your school-age child at a school or the local school office.", MIG),
                step("Measles vaccination proof", "Needed for Kita and school.", "https://www.masernschutz.de"),
                step("Children's health insurance", "In public health insurance, children are usually insured free with a parent." if mode in ("work", "family") or eu else "Make sure your children have health insurance too.", "https://www.bundesgesundheitsministerium.de"),
            ]
        if family_steps:
            sections.append(("👨‍👩‍👧 Your family", family_steps))

    return sections
