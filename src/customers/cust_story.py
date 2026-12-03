"""Plain-language story line for every use case, for presenting to an audience that knows
nothing about the technology. One "intro" that sets the scene, then one sentence or two per
step, in the same order as the steps in cust_content.py. Each step sentence says what this
link is and why it matters, without product jargon. Technical detail stays in cust_links.py.
"""

STORY = {
# ---------------------------------------------------------------- Global Port Operator
"pt-crane": dict(
    intro="A quay crane lifts containers off ships all day. If it breaks under load, a ship waits, and a waiting ship costs a lot of money. This is the story of catching the problem early and fixing it at a quiet moment.",
    steps=[
        "The crane has sensors, a bit like a fitness tracker. Every few seconds they report how hard the motor works, how hot it runs and how much it shakes.",
        "Those readings travel over one shared pipe, so every system that needs them gets the same data at the same time, without anyone copying files.",
        "The maintenance team's screen shows each crane's condition live. Today it spots that the hoist gearbox is shaking more than normal.",
        "The system compares this crane with its history and with similar cranes, and gives it a health score: there is about a one in three chance it fails in the next two weeks.",
        "Before anyone climbs up, cameras and a drone take pictures of the parts that wear out. The software looks at the photos and points out worn ropes.",
        "An assistant reads past repairs and suggests what is probably wrong and how it was fixed last time, so the planner does not start from a blank page.",
        "A repair job is created in the maintenance system the team already uses, with the parts, the people and the safety steps it needs.",
        "Maximo's own scheduler looks at the ship schedule and finds the gap where taking the crane out costs the fewest lost hours.",
        "The engineering lead approves the job in Maximo. Nothing happens to the crane without a person agreeing.",
    ]),
"pt-eta": dict(
    intro="A ship is running six hours late. If the port only finds out when it arrives, the cranes and the crews are in the wrong place. This is the story of seeing the delay early and changing the plan calmly.",
    steps=[
        "Ships broadcast where they are and how fast they go, and shipping lines send their schedules. The port collects all of it.",
        "Everything goes into one shared pipe, where a small program keeps checking whether each ship will still make its slot at the quay.",
        "A forecasting model, which the port chooses itself, has learned from years of past voyages. It says when the ship will really arrive, and how sure it is.",
        "A planning tool reshuffles the quay slots, the cranes and the yard space for the late ship and the ships around it, and shows two options with their cost.",
        "Each option is checked against the port's rules, such as which dangerous goods may not sit next to each other, and which containers customs is holding.",
        "The berth planner sees both options side by side and picks one. The decision and the reason are recorded.",
        "The chosen plan goes to the system that drives the terminal. That system stays in charge of the equipment.",
        "Shipping lines and truck companies get the new arrival time and deadlines automatically, through the port's online connections.",
    ]),
"pt-exc": dict(
    intro="A container has left its planned route and will miss its next ship. The customer will be unhappy if they hear it from someone else first. This is the story of the port telling them first, with options.",
    steps=[
        "The tracking service notices the container has left its expected area and raises an alert.",
        "The alert joins the container's full history in the shared pipe, so everyone sees the same story.",
        "A live view tells the digital assistant where the container is now, what booking it belongs to and what comes next on its journey.",
        "A digital assistant, an AI agent, starts working on the problem like a junior colleague: who is the customer, what was promised, and what are the options?",
        "The customer directory makes sure the assistant has the right customer and the right contact, even if different systems spell the name differently.",
        "A planning tool compares sending the container by sea, rail or road, with the cost and arrival time of each.",
        "The assistant finds the shipping documents it would need to change, from the port's document store, and only those it is allowed to see.",
        "A customer service person reviews the recommendation and approves it. The assistant never sends anything on its own.",
        "Everything the assistant looked at and did is recorded, so anyone can check later why the customer got that advice.",
    ]),
"pt-co2": dict(
    intro="A big customer wants to know the carbon footprint of its containers through the port, and wants numbers it can show its auditor. This is the story of answering from real measurements, not estimates.",
    steps=[
        "Electric trucks, crane meters and fuel pumps measure the energy that is actually used.",
        "The cranes and terminal vehicles also report how many containers they moved and for how long.",
        "All these readings are collected and checked: missing readings and odd values are flagged before anyone uses them.",
        "The clean readings are stored once, in one place, so every report uses the same numbers.",
        "The sustainability tool turns energy and fuel into carbon, using recognised calculation methods.",
        "The result is published as a ready-to-use data set with its origin shown, so an auditor can trace every number back to a meter.",
        "The customer gets its own numbers, and only its own, through a secure online connection.",
    ]),
"pt-cost": dict(
    intro="Management wants to know what technology really costs for each container the port moves, and which systems are risky. This is the story of putting cost and risk in the same language as the business.",
    steps=[
        "A tool measures how much computing each application uses in the port's own container platform, and turns that into money.",
        "Another tool reads the cloud bills from every provider and splits them by application and team.",
        "The storage and backup platform reports how much storage and protection each application uses.",
        "A cost tool adds licences, people and data centres, and divides it all by containers moved, per terminal.",
        "A risk tool adds what could go wrong with each application: security holes, expiring certificates, weak recovery plans.",
        "Managers can simply ask questions in plain language, and a digital assistant answers from the cost and risk figures.",
        "Terminal leaders compare their cost per container with other terminals and decide where to invest and what to switch off.",
    ]),
"pt-gate": dict(
    intro="Every afternoon, trucks queue at the port gate. Drivers wait, roads clog, and containers are dug out of the stack at the last minute. This is the story of lining everything up before the truck arrives.",
    steps=[
        "A trucking company books a time slot to collect a container, on the port's website or app.",
        "The port's online front door checks that the trucking company is who it says it is, and passes the booking on.",
        "The rules check whether the container may leave: customs cleared, fees paid, nothing dangerous blocking it.",
        "Gate cameras, yard cranes and bookings all report into the shared pipe, so the port knows what is happening right now.",
        "A forecasting model, chosen by the port, predicts how many trucks will come in each half hour of the next shift.",
        "A planning tool moves booked containers to the top of their stacks before the trucks arrive, so nobody digs at the last minute.",
        "The terminal's own system carries out the moves and opens the gate for the truck.",
    ]),
"pt-spares": dict(
    intro="A spare part for the crane takes six weeks to arrive. If it is not on the shelf when the crane needs it, the crane stands still for weeks. This is the story of buying it in time, but not too early.",
    steps=[
        "The prediction tool says how likely each crane part is to fail in the next three months.",
        "The maintenance system knows how many spares are on the shelf, how long new ones take and what is already on order.",
        "The history of past failures and supplier deliveries, across all terminals, is brought together in one place.",
        "Maximo works out how many spares each terminal should keep, so cranes keep running without filling warehouses.",
        "The materials planner reviews the change and approves the purchase in Maximo.",
        "The order goes to the supplier electronically, and the supplier confirms it the same way.",
        "When the part arrives, it is booked in and reserved for the repair that needs it.",
    ]),
"pt-field": dict(
    intro="It is the middle of the night. A container carrier has broken down, and one technician is standing next to it. This is the story of getting it fixed first time, safely, without waking anyone up.",
    steps=[
        "The driver reports the fault from the cab, and the job appears on the technician's phone.",
        "The phone shows the machine's history, other open jobs and the step-by-step repair plan, even where there is no signal.",
        "The technician asks the assistant in plain words what is likely wrong, and it answers from past repairs on similar machines.",
        "The manufacturer's manual and the safety procedure for switching the machine off open on the same screen.",
        "The technician takes a photo of a hose. The phone itself checks the picture and highlights the worn spot.",
        "When the job is done, the technician records what was wrong and what was used. That record makes future predictions better.",
    ]),
# ---------------------------------------------------------------- Network Hub Airline
"ha-turn": dict(
    intro="A large aircraft reports a fault while it is still in the air. On the ground, there are only ninety minutes before its next flight. This is the story of deciding before it lands.",
    steps=[
        "The aircraft maker's monitoring service spots a warning in the aircraft's own data while it is flying.",
        "The warning joins the live flight information and the schedule in one shared pipe, so engineering and operations see the same thing.",
        "The rules on what the aircraft may fly with, and the repair instructions, are read from the airline's document library.",
        "A digital assistant, an AI agent, checks existing defects and spare parts and drafts the likely repair and how long it takes.",
        "A repair job, with parts and people, is created in the maintenance system before the aircraft lands.",
        "If the repair will take too long, a planning tool suggests swapping aircraft, without breaking maintenance or crew rules.",
        "The duty engineer and the operations controller agree on one screen. People make the call.",
        "Everything the assistant read and suggested is recorded, so the decision can be explained later.",
    ]),
"ha-gov": dict(
    intro="Fifty teams across the airline are building AI tools, with different AI providers. The board asks a simple question: which of them can see our customers' personal data? This is the story of being able to answer.",
    steps=[
        "A team wants to build an assistant that answers customers about their booking and loyalty points.",
        "Before building, the team registers the idea, which AI it uses and what risk it carries. Its code is checked for known security weaknesses.",
        "The assistant runs in a controlled place where it can only use the tools it was given, and every action is written down. Assistants built elsewhere are found and checked the same way.",
        "The data rules mean the assistant sees the customer's loyalty level, but never their passport or face data.",
        "Each assistant gets its own identity, like a staff badge, with a named owner. Its access can be switched off in a second.",
        "The assistant and the data it uses stay inside the country, on a platform the airline controls, which keeps proof of compliance as it runs.",
        "A security tool watches who touches sensitive data and raises an alarm if something looks wrong.",
        "The assistant is tested regularly, for quality and for harmful answers, and the results feed the risk view the board sees.",
    ]),
"ha-cargo": dict(
    intro="A shipment of expensive computer servers has missed its connecting flight at the hub. The customer will call soon. This is the story of fixing it before they do.",
    steps=[
        "The cargo system records that the shipment did not make its planned flight.",
        "A small program watching the shared pipe notices the miss within seconds.",
        "A live view shows which next flights have space, and whether the boxes fit through the aircraft door.",
        "The rules check weight, size and special handling for each possible flight.",
        "A planning tool picks the best flight or freighter for these pieces.",
        "A digital assistant drafts the new booking and the message to the customer for the cargo team.",
        "The forwarding company receives the new plan automatically through the online connection.",
    ]),
"ha-build": dict(
    intro="The engineering team wants a new AI assistant for the hangar. This is the story of going from idea to everyday use without losing control of risk or cost.",
    steps=[
        "Engineering asks for an assistant that answers technicians' questions about parts and manuals.",
        "An AI coding partner helps developers plan and write the assistant, and flags risky code as it is written.",
        "Before release, a risk tool checks the software's building blocks for security holes and expiring certificates.",
        "The assistant is registered and tested, so the airline knows what it is and how well it works.",
        "It runs with only the tools it was granted, inside guardrails.",
        "The manuals and pictures it searches are stored on fast storage close to where it runs, so answers come quickly.",
        "A cost tool shows what this one assistant costs to run each month.",
        "The cost rolls up to the engineering division, next to everything else it spends on technology.",
    ]),
"ha-disrupt": dict(
    intro="Fog closes the hub for three hours. Thousands of passengers will miss their connections. This is the story of giving them a new plan before they even land.",
    steps=[
        "Weather and air traffic services report that fewer aircraft can land for the next three hours.",
        "Cancellations, delays and the affected passengers are shared once, through the shared pipe.",
        "A live view shows the seats left on every flight and which connections are at risk.",
        "The rules work out what each passenger is entitled to: rebooking, hotel, meals, depending on ticket, status and law.",
        "A planning tool rebooks everyone at once, protecting the tightest connections first.",
        "A digital assistant explains the new trip to each passenger in the app and handles simple requests.",
        "New boarding passes and vouchers are sent to the app and partners automatically.",
        "Every conversation the assistant had is recorded, so the airline can check how it treated passengers.",
    ]),
"ha-engine": dict(
    intro="Several engines are slowly wearing. Taking an engine off at short notice is very expensive. This is the story of planning engine changes months ahead.",
    steps=[
        "After each flight, the engine maker sends health data about every engine.",
        "The data arrives once, through the shared pipe, and is stored for history.",
        "The maintenance screen tracks each engine's wear against its limits and warns when it gets close.",
        "The prediction tool estimates the month each engine will reach its limit.",
        "Maximo's scheduler lines up engine changes with workshop slots, spare engines and the flight schedule.",
        "The jobs are created in the maintenance system, and spare engines are reserved.",
        "The engine engineer reviews and approves the plan in Maximo.",
    ]),
# ---------------------------------------------------------------- Growth Hub Airline
"ga-safe": dict(
    intro="Three crews describe the same risky landing in three different ways. If nobody connects them, the pattern is missed. This is the story of seeing it within days, while protecting who reported it.",
    steps=[
        "Pilots, engineers and trainers file safety reports in the safety system.",
        "The reports and their attachments are collected and prepared so a computer can read them.",
        "The original reports are kept safely, under retention rules, as the official record.",
        "Names and staff numbers are removed before any AI reads the text, so nobody can tell who reported.",
        "A language model the airline chooses sorts the reports by type of hazard and groups those that describe the same thing.",
        "An assistant shows the safety analyst the new groups, with links back to the original reports.",
        "The analyst opens an investigation and assigns actions to the right teams.",
        "The airline keeps checking that the AI still sorts reports correctly, compared with the analysts' own decisions.",
    ]),
"ga-offer": dict(
    intro="A loyal customer is looking at flights in the app. The airline wants to offer them the right extras, and only use data they agreed to share. This is the story of a personal offer done properly.",
    steps=[
        "The customer searches for a flight in the app or through a travel agent.",
        "The search is shared once through the shared pipe, with its context.",
        "The customer directory confirms who this customer is and links their loyalty account and past trips.",
        "The data rules check what the customer agreed to. Anything they did not agree to is hidden from the AI.",
        "A model chosen by the airline scores which extras this customer is most likely to want: seat, bag, lounge or upgrade.",
        "The airline's commercial rules decide what may be offered and at what price.",
        "The offer goes back to the app within a fraction of a second.",
        "The airline checks that offers stay fair across markets and customer groups.",
    ]),
"ga-fuel": dict(
    intro="Fuel is one of the airline's biggest costs and its biggest source of carbon. This is the story of finding where planes burn more than planned, and why.",
    steps=[
        "For every flight, the plan, the fuel actually burned, the load and the weather are recorded.",
        "Every night, these records are collected and checked for gaps.",
        "They are stored in one place, building a history of every flight.",
        "A model chosen by the airline separates the extra fuel into causes: extra fuel carried, taxiing, routing.",
        "The same numbers are turned into carbon reports for sustainability.",
        "Dispatchers and the fuel team get route-by-route suggestions to review.",
    ]),
"ga-scale": dict(
    intro="The airline plans to carry three times as many passengers. Will its websites and apps keep up, and what will that cost per passenger? This is the story of growing without surprises.",
    steps=[
        "Every new route brings more searches, bookings and check-ins.",
        "The shared pipe shows how much traffic each service and partner creates.",
        "A monitoring tool follows each customer journey and spots slow parts before customers notice.",
        "A risk tool links each problem to the software change that caused it, even with several releases a week.",
        "A cost tool shows what each digital service costs to run.",
        "Another tool forecasts cloud bills as traffic grows and finds where to save.",
        "The data behind the services is backed up and can be restored quickly.",
        "Everything rolls up to one number the board understands: technology cost per passenger.",
    ]),
"ga-guest": dict(
    intro="A customer asks in the app to move their flight and add a bag. This is the story of an AI assistant doing it safely, and handing over to a person when it should.",
    steps=[
        "The customer writes their request in their own words in the app.",
        "A digital assistant works out what is being asked and which steps it needs.",
        "The customer directory confirms who the customer is and finds their booking.",
        "The assistant gets a temporary key that opens only this one booking, for a short time.",
        "The assistant makes the change and adds the bag in the booking system.",
        "If the customer disagrees with the price, the whole conversation goes to a person, who picks it up without asking again.",
        "Everything the assistant did is recorded and checked against the airline's policies.",
    ]),
"ga-mro": dict(
    intro="The fleet is doubling. Some parts may be failing more often than the maker promised. This is the story of spotting it early, before it causes delays.",
    steps=[
        "The engineering system records every part taken off an aircraft and every defect found.",
        "Every night, these records are copied into the shared data platform.",
        "The maintenance system knows each part by serial number and which aircraft it sits on.",
        "The reliability tool calculates how long each type of part lasts, and flags those that fail too soon.",
        "Inspection pictures are checked by software to confirm what the engineers found.",
        "The reliability history is kept for the airline's reliability review.",
        "The review board agrees actions, such as changing an inspection interval, and they go straight into Maximo as jobs and new intervals.",
    ]),
# ---------------------------------------------------------------- Hub Airport Operator
"ap-queue": dict(
    intro="Several late flights will arrive together at two in the morning. If passport control is not ready, queues will build fast. This is the story of opening the right number of lanes before the crowd arrives.",
    steps=[
        "The airport's flight system knows the latest arrival times and gates.",
        "Sensors at passport control measure how long people are waiting right now.",
        "Both feeds come together in the shared pipe, giving one live view per checkpoint.",
        "A forecasting model chosen by the airport predicts how many passengers will arrive at each checkpoint, every fifteen minutes.",
        "A planning tool works out how many lanes and officers are needed to keep waiting times short.",
        "The duty manager shares the plan with the border and security teams and agrees it with them.",
        "Signs and the airport app guide passengers to the shortest queues.",
    ]),
"ap-recover": dict(
    intro="Airspace reopens after a closure. 140 delayed flights want to land within three hours. This is the story of every partner working from the same plan.",
    steps=[
        "Air traffic control announces the reopening and how many aircraft can land per hour.",
        "Airline schedules, aircraft progress and parking stand status all flow into one shared picture.",
        "A live view shows where every flight and every parking stand is right now.",
        "A planning tool assigns parking stands and gates for the wave of arrivals, respecting aircraft size.",
        "The airport's recovery procedures are read from its document library.",
        "A digital assistant drafts the recovery plan, the partner briefing and the expected bag volumes.",
        "The duty manager approves, and each airline and handler receives its own actions.",
        "The baggage team knows how many bags to expect and which transfer bags are at risk.",
        "Every source and approval is recorded for the review after the event.",
    ]),
"ap-orat": dict(
    intro="A new airport is being built. Before it opens, the operator must prove it is ready, and carry over what works today. This is the story of opening on evidence.",
    steps=[
        "Contractors hand over information about every lift, bridge, conveyor and building system.",
        "That information is loaded and checked against the airport's data standard.",
        "The maintenance system holds one list of assets for both airports, with maintenance plans ready from day one.",
        "Trial results at the new airport sit next to the performance history of today's airport.",
        "Readiness measures are published with owners and quality scores, so everyone trusts the same numbers.",
        "An energy and carbon starting point is set for the new terminal.",
        "Each readiness gate is approved with the evidence attached.",
    ]),
"ap-ops": dict(
    intro="On the busiest day, check-in slows down because a connection between two systems is failing. This is the story of finding it, fixing it and proving it is safe, in minutes.",
    steps=[
        "A monitoring tool sees that responses between two airport systems are getting slow.",
        "A risk tool links the problem to yesterday's software change and to a security certificate that is about to expire.",
        "A digital assistant writes the incident summary for the duty manager and the update for partners.",
        "An AI coding partner drafts the fix and its test, and an engineer reviews it before release.",
        "The affected data is restored from its last good copy.",
        "What the assistant wrote and who approved it are recorded.",
        "The cost of the system and its incidents is used to plan the budget for keeping systems up at the new airport.",
    ]),
"ap-bag": dict(
    intro="A motor in the baggage system trips twice a week at peak times. When it stops, bags miss flights. This is the story of fixing it before it stops the bag hall.",
    steps=[
        "The baggage system reports how much power each motor draws, jams and stoppages.",
        "That data flows through the shared pipe to the maintenance team.",
        "The maintenance screen shows each conveyor's condition and spots the motor drawing more power than it should.",
        "The prediction tool estimates which motors are likely to fail this week.",
        "Cameras over the belts check rollers and belts for wear.",
        "A repair job, with spare parts, is created in the maintenance system.",
        "Maximo's scheduler picks a night window when few bags are moving and a bypass route is free.",
    ]),
"ap-energy": dict(
    intro="Air conditioning runs at full power even when parts of the terminal are half empty. This is the story of cooling following the flight schedule, and showing the savings.",
    steps=[
        "The building management system reports how hard the chillers work and how warm each area is.",
        "The maintenance screen tracks how efficient each chiller is and flags the tired ones.",
        "The airport's flight system says which gates and piers are used, hour by hour.",
        "A model chosen by the airport predicts how many people will be in each area, and how much cooling it needs.",
        "A planning tool sets the chillers and temperatures to keep people comfortable with the least energy.",
        "The sustainability tool turns the energy saved into carbon saved, per passenger.",
        "Terminal engineers review the plan and the savings every morning.",
    ]),
}

# Short board labels: one per step, a few plain words, drawn on the whiteboard next to the line
# that arrives at that step (the first one sits at the starting block). Keep each under 28 characters.
LABELS = {
"pt-crane": ["Crane sends its readings", "Share readings once", "Spot unusual shaking", "Score the failure risk", "Check photos for wear", "Suggest the likely fix", "Create the repair job", "Find the quietest slot", "Engineer approves"],
"pt-eta": ["Ships report position", "Watch every arrival", "Predict the real arrival", "Re-plan quay and cranes", "Check port rules", "Planner picks a plan", "Send plan to terminal", "Tell lines and truckers"],
"pt-exc": ["Container goes off route", "Raise the alert", "Where is it now?", "Assistant takes the case", "Find the right customer", "Compare sea, rail, road", "Fetch the documents", "Agent approves the advice", "Record what was done"],
"pt-co2": ["Meters measure energy", "Machines report moves", "Collect and clean data", "Store one set of numbers", "Turn energy into carbon", "Publish with its origin", "Share with the customer"],
"pt-cost": ["Measure platform use", "Read the cloud bills", "Add storage and backup", "Cost per container moved", "Add the risk of each app", "Ask in plain language", "Leaders decide"],
"pt-gate": ["Trucker books a slot", "Check the trucker", "May the box leave?", "Gate and yard report in", "Predict truck arrivals", "Pre-move the boxes", "Terminal opens the gate"],
"pt-spares": ["Which parts may fail", "What is on the shelf", "Bring history together", "Work out stock levels", "Planner approves", "Order from supplier", "Book in and reserve"],
"pt-field": ["Driver reports a fault", "Job opens on the phone", "Ask what is wrong", "Open manual and safety", "Photo finds the worn hose", "Record the repair"],
"ha-turn": ["Aircraft warns in flight", "Share with all teams", "Read the rules and manuals", "Draft repair and time", "Open the job before landing", "Swap aircraft if needed", "People agree the plan", "Record the decision"],
"ha-gov": ["Team wants an assistant", "Register and check it", "Run it with guardrails", "Hide personal data", "Give it its own badge", "Keep it in the country", "Watch for misuse", "Test it regularly"],
"ha-cargo": ["Shipment misses its flight", "Notice it in seconds", "Which flights have space", "Check weight and size", "Pick the best flight", "Draft booking and message", "Tell the forwarder"],
"ha-build": ["Engineering asks for help", "AI partner helps build it", "Check for security holes", "Register and test it", "Run it with guardrails", "Fast storage for manuals", "What it costs to run", "Roll up to the division"],
"ha-disrupt": ["Fog cuts landings", "Share the disruption once", "Seats and connections", "What each person is owed", "Rebook everyone at once", "Explain the new trip", "Send passes and vouchers", "Record every conversation"],
"ha-engine": ["Engines report health", "Share and keep history", "Track wear against limits", "Predict the month", "Plan engine changes", "Create jobs, reserve spares", "Engineer approves"],
"ga-safe": ["Crews file reports", "Collect and prepare", "Keep the official record", "Remove names first", "Group similar hazards", "Show the analyst", "Open the investigation", "Keep checking the AI"],
"ga-offer": ["Customer searches", "Share the search", "Recognise the customer", "Respect their consent", "Score the best extras", "Apply pricing rules", "Show the offer", "Check offers are fair"],
"ga-fuel": ["Record fuel per flight", "Collect every night", "Build the flight history", "Find why fuel was extra", "Turn into carbon", "Suggest route changes"],
"ga-scale": ["More bookings arrive", "See traffic per service", "Spot slow journeys", "Find the change to blame", "Cost per service", "Forecast cloud bills", "Back up the data", "Cost per passenger"],
"ga-guest": ["Customer asks in the app", "Assistant understands", "Find the booking", "Key for this booking only", "Change flight, add bag", "Hand over to a person", "Record and check"],
"ga-mro": ["Parts removed and defects", "Copy every night", "Know every serial number", "Find parts failing early", "Check inspection photos", "Keep the history", "Board agrees actions"],
"ap-queue": ["Latest arrival times", "Measure queues now", "One live view", "Predict passengers", "Plan lanes and staff", "Agree with partners", "Guide people to lanes"],
"ap-recover": ["Airspace reopens", "One shared picture", "Where everything is", "Assign stands and gates", "Read recovery procedures", "Draft the recovery plan", "Approve and brief partners", "Prepare for the bags", "Record for the review"],
"ap-orat": ["Contractors hand over", "Load and check", "One asset list", "Compare with today", "Publish readiness measures", "Set energy baseline", "Approve each gate"],
"ap-ops": ["Systems get slow", "Find the cause", "Write the incident note", "Draft and review the fix", "Restore the data", "Record who approved", "Plan the budget"],
"ap-bag": ["Belts report power use", "Share with maintenance", "Spot the struggling motor", "Predict this week's failures", "Cameras check belts", "Create the repair job", "Pick a quiet night"],
"ap-energy": ["Chillers report", "Track chiller efficiency", "Which gates are busy", "Predict cooling need", "Set the chillers", "Count carbon saved", "Engineers review"],
}

# Short board labels for the strategy traces: what each IBM block does for that pillar, in plain
# words, drawn on the dotted line from the pillar's sticky note to the block. 26 characters at most.
PLABELS = {
"port": {
    "p1": {"in_cf": "Share every event once", "da_mdm": "One view of each customer", "da_intel": "Trusted shipment data", "in_api": "Open to partners online", "da_wxd": "Keep the full history"},
    "p2": {"mx_manage": "Schedule and approve work", "mx_monitor": "Watch machines live", "mx_predict": "Predict failures", "mx_mvi": "Spot wear in photos", "mx_ai": "Suggest fixes", "in_cf": "Stream machine data", "au_opt": "Plan berths and yard", "pl_scale": "Store images and data"},
    "p3": {"ai_rhai": "Run the port's own AI", "ai_orch": "Agents do routine work", "ai_gov": "Keep AI in check", "in_ctx": "Give agents live facts", "da_intel": "Know what data AI uses", "op_bob": "Build AI apps faster", "op_concert": "Watch app risk", "pl_sov": "Keep AI in the country"},
    "p4": {"da_esg": "Count carbon properly", "da_int": "Collect meter data", "da_wxd": "One set of numbers", "da_intel": "Show where data came from", "mx_manage": "Track energy per machine"},
    "p5": {"op_apptio": "Cost per container", "op_cloud": "Control cloud bills", "op_kube": "Cost per workload", "op_concert": "Rank apps by risk", "pl_fusion": "Storage cost and backup"},
},
"hubair": {
    "p1": {"ai_gov": "One register of all AI", "ai_orch": "Agents with guardrails", "ai_rhai": "Any model, own platform", "da_intel": "Protect personal data", "pl_vault": "A badge for each agent", "pl_sec": "Watch data access", "pl_sov": "Keep AI in the country", "op_bob": "Build AI apps safely", "op_concert": "Check app risk", "op_apptio": "AI cost per division", "op_cloud": "Control cloud AI bills", "op_kube": "Cost per agent", "pl_fusion": "Data services for AI", "pl_scale": "Fast data for AI"},
    "p2": {"in_cf": "Live aircraft data", "mx_manage": "Schedule and approve work", "mx_predict": "Predict failures", "da_cc": "Manuals at hand", "au_opt": "Swap aircraft if needed"},
    "p3": {"pl_id": "Sign in with your face", "pl_sec": "Guard biometric data", "da_mdm": "One view of each traveller", "da_intel": "Respect consent", "in_api": "Connect app and partners"},
    "p4": {"in_cf": "Share live ops data", "in_b2b": "Messages with partners", "da_wxd": "Keep safety history", "in_ctx": "Live picture for staff"},
    "p5": {"in_cf": "Track every shipment", "au_odm": "Check cargo rules", "au_opt": "Pick the best flight", "ai_orch": "Agent rebooks cargo", "in_api": "Connect forwarders"},
},
"growair": {
    "p1": {"pl_ocp": "One platform everywhere", "in_cf": "Share events at scale", "au_flow": "Automate approvals", "au_opt": "Plan with more aircraft", "au_it": "Spot slow services", "op_apptio": "Cost per passenger", "op_cloud": "Control cloud bills", "op_kube": "Cost per service", "op_concert": "Catch risky changes", "pl_fusion": "Back up and recover", "pl_scale": "Fast shared storage"},
    "p2": {"da_mdm": "Know each customer", "au_odm": "Apply pricing rules", "ai_rhai": "Pick the right offer", "in_api": "Sell in app and agents", "da_intel": "Respect consent"},
    "p3": {"da_cc": "Keep the reports safe", "da_int": "Collect the reports", "ai_rhai": "Group similar hazards", "ai_gov": "Check the AI is right", "da_intel": "Remove names first", "pl_sov": "Keep data in the country"},
    "p4": {"da_esg": "Count carbon per flight", "da_wxd": "Keep fuel history", "ai_rhai": "Find extra fuel burn", "da_int": "Collect flight data"},
    "p5": {"ai_orch": "Assistants for staff", "ai_gov": "Use AI responsibly", "da_intel": "Safe data to learn on", "op_bob": "Help staff build apps"},
},
"airport": {
    "p1": {"mx_manage": "One list of all assets", "da_wxd": "Keep performance history", "da_intel": "Trusted readiness data", "pl_ocp": "Platform for both sites", "au_flow": "Approve each gate", "op_apptio": "Plan technology budget", "pl_fusion": "Back up and recover", "pl_scale": "Store plans and images"},
    "p2": {"ai_rhai": "Predict passenger flows", "au_opt": "Plan lanes and staff", "in_cf": "Live queue data", "pl_id": "Sign in with your face", "pl_sec": "Guard biometric data", "pl_sov": "Keep data in the country"},
    "p3": {"in_cf": "Share live ops data", "in_ctx": "One live picture", "ai_orch": "Agents draft plans", "da_cc": "Procedures at hand", "au_opt": "Plan stands and gates", "ai_gov": "Record what AI did", "op_concert": "Find what broke", "op_bob": "Fix code faster"},
    "p4": {"da_esg": "Count carbon saved", "mx_manage": "Look after equipment", "mx_monitor": "Watch chiller efficiency", "da_int": "Collect building data", "da_wxd": "Keep energy history", "op_cloud": "Control cloud bills", "op_kube": "Cost per application"},
},
}
