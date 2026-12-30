"""The invented content of QDT County: departments, staff, meetings, documents,
events, news, jobs, alerts and pages. tools/make_content.py writes it to
content/ and data/. All the people, meetings, documents and numbers are invented.
Phone numbers use the 555-01xx range for fiction, and email addresses use the
reserved domain qdtcounty.example.
"""

SITE = {
    "name": "QDT County",
    "state": "Virginia",
    "seat": "QDT Courthouse",
    "address": "100 Courthouse Square, QDT Courthouse, Virginia 00000",
    "mail": "Post Office Box 100, QDT Courthouse, Virginia 00000",
    "phone": "(434) 555-0100",
    "email": "info@qdtcounty.example",
    "hours": "Monday to Friday, 8:30 a.m. to 5:00 p.m.",
    "emergency": "911",
    "population": 11204,
    "area_square_miles": 491,
    "notice": "This is a demonstration site for a fictional county. It is not the website of a government.",
}

TOP_TASKS = [
    ("Pay a tax bill", "/residents/taxes-and-payments/", "taxes"),
    ("Find agendas and minutes", "/meetings/", "documents"),
    ("Apply for a permit", "/residents/permits/", "permits"),
    ("Trash and recycling", "/residents/trash-and-recycling/", "trash"),
    ("Find a job with the County", "/jobs/", "jobs"),
    ("Get emergency alerts", "/residents/alerts/", "alert"),
    ("See the county map", "/about/maps/", "map"),
    ("Contact a department", "/departments/", "phone"),
]

MENU = [
    ("Residents", "/residents/", [
        ("Taxes and payments", "/residents/taxes-and-payments/"),
        ("Permits", "/residents/permits/"),
        ("Trash and recycling", "/residents/trash-and-recycling/"),
        ("Emergency alerts", "/residents/alerts/"),
        ("Public records (FOIA)", "/foia/"),
        ("Questions and answers", "/residents/questions/"),
        ("Telephone numbers", "/residents/telephone-numbers/"),
    ]),
    ("Government", "/government/", [
        ("Board of Supervisors", "/government/board-of-supervisors/"),
        ("Agendas and minutes", "/meetings/"),
        ("Departments", "/departments/"),
        ("Constitutional officers", "/government/constitutional-officers/"),
        ("Budget and finance", "/government/budget/"),
        ("Ordinances and policies", "/government/ordinances-and-policies/"),
        ("Document center", "/documents/"),
    ]),
    ("Business", "/business/", [
        ("Economic development", "/business/economic-development/"),
        ("Available sites", "/business/available-sites/"),
        ("Incentives", "/business/incentives/"),
        ("Farms and forests", "/business/farms-and-forests/"),
        ("Broadband", "/business/broadband/"),
    ]),
    ("Visit", "/visit/", [
        ("Things to do", "/visit/things-to-do/"),
        ("Historic sites", "/visit/historic-sites/"),
        ("Parks and trails", "/visit/parks-and-trails/"),
        ("Events", "/events/"),
    ]),
    ("About", "/about/", [
        ("About QDT County", "/about/"),
        ("History", "/about/history/"),
        ("County facts", "/about/county-facts/"),
        ("Maps", "/about/maps/"),
        ("News and notices", "/news/"),
        ("Jobs", "/jobs/"),
        ("Contact us", "/contact/"),
    ]),
]

# Virginia state holidays for the working-day count of the FOIA dates (invented
# list for the demonstration, close to the real calendar).
HOLIDAYS = [
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-05-25", "2026-06-19", "2026-07-03", "2026-09-07",
    "2026-10-12", "2026-11-03", "2026-11-11", "2026-11-25", "2026-11-26", "2026-11-27", "2026-12-24",
    "2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15", "2027-05-31", "2027-06-18", "2027-07-05",
    "2027-09-06", "2027-10-11", "2027-11-02", "2027-11-11", "2027-11-24", "2027-11-25", "2027-11-26",
    "2027-12-24",
]

# ------------------------------------------------------------------ staff
# (file name, name, role, department, district, phone extension)
STAFF = [
    ("jordan-alder", "Jordan Alder", "Chair, Board of Supervisors", "administration", "Courthouse", "0110"),
    ("morgan-ashby", "Morgan Ashby", "Vice Chair, Board of Supervisors", "administration", "Pine", "0110"),
    ("casey-brookfield", "Casey Brookfield", "Member, Board of Supervisors", "administration", "Mill", "0110"),
    ("taylor-rowan", "Taylor Rowan", "Member, Board of Supervisors", "administration", "River", "0110"),
    ("riley-hartwell", "Riley Hartwell", "Member, Board of Supervisors", "administration", "Fields", "0110"),
    ("pat-sample", "Pat Sample", "County Administrator", "administration", "", "0101"),
    ("avery-lindell", "Avery Lindell", "Deputy County Administrator and Clerk to the Board", "administration", "", "0102"),
    ("kim-thornbury", "Kim Thornbury", "FOIA Officer", "administration", "", "0103"),
    ("chris-vance", "Chris Vance", "Communications and Web Coordinator", "administration", "", "0104"),
    ("quinn-holloway", "Quinn Holloway", "Commissioner of the Revenue", "commissioner-of-the-revenue", "", "0120"),
    ("drew-castellan", "Drew Castellan", "Treasurer", "treasurer", "", "0125"),
    ("jamie-okafor", "Jamie Okafor", "Director of Planning and Zoning", "planning-and-zoning", "", "0130"),
    ("robin-delgado", "Robin Delgado", "Building Official", "building-inspections", "", "0135"),
    ("sam-whitaker", "Sam Whitaker", "Sheriff", "sheriff", "", "0140"),
    ("kerry-nguyen", "Kerry Nguyen", "Emergency Services Coordinator", "emergency-services", "", "0145"),
    ("dana-mercer", "Dana Mercer", "Director of Social Services", "social-services", "", "0150"),
    ("lee-barrows", "Lee Barrows", "Director of Parks and Recreation", "parks-and-recreation", "", "0155"),
    ("terry-calloway", "Terry Calloway", "Solid Waste Manager", "solid-waste", "", "0160"),
    ("jesse-moreau", "Jesse Moreau", "Director of Economic Development", "economic-development", "", "0165"),
    ("shawn-patel", "Shawn Patel", "General Registrar", "elections", "", "0170"),
]

# --------------------------------------------------------------- departments
# (file name, title, kind, icon, head, phone extension, hours, summary, body, services)
HOURS = "Monday to Friday, 8:30 a.m. to 5:00 p.m."
DEPARTMENTS = [
    ("administration", "County Administration", "department", "government", "pat-sample", "0101", HOURS,
     "County Administration carries out the decisions of the Board of Supervisors and manages the daily work of the County.",
     "The County Administrator leads the staff of the County. The office prepares the budget, manages the County "
     "finances and supports the Board of Supervisors.\n\nThe office also answers requests for public records under the "
     "Virginia Freedom of Information Act.",
     ["Budget and finance", "Support for the Board of Supervisors", "Public records requests", "Human resources",
      "County website and news"]),
    ("commissioner-of-the-revenue", "Commissioner of the Revenue", "constitutional officer", "taxes", "quinn-holloway",
     "0120", HOURS,
     "The Commissioner of the Revenue assesses personal property and business taxes, and helps residents with state income tax forms.",
     "The Commissioner of the Revenue is an elected constitutional officer. The office keeps the records of personal "
     "property, such as cars, trucks, boats and trailers.\n\nThe office also manages the land use program and the tax relief "
     "program for older residents and residents with disabilities.",
     ["Personal property assessments", "Business licenses", "Land use program", "Tax relief for older residents and residents with disabilities",
      "Help with Virginia income tax forms"]),
    ("treasurer", "Treasurer", "constitutional officer", "taxes", "drew-castellan", "0125", HOURS,
     "The Treasurer collects taxes and fees, and keeps the money of the County.",
     "The Treasurer is an elected constitutional officer. The office sends the tax bills and collects the payments. "
     "Real estate and personal property taxes are due on June 5 and December 5.\n\nYou can pay at the office, by mail, "
     "or with the online payment service of the County.",
     ["Real estate tax bills", "Personal property tax bills", "Dog licenses", "Payment plans", "Payments by mail and online"]),
    ("planning-and-zoning", "Planning and Zoning", "department", "map", "jamie-okafor", "0130", HOURS,
     "Planning and Zoning helps the County plan its growth, and makes sure that land use agrees with the zoning ordinance.",
     "The department supports the Planning Commission and the Board of Supervisors. It prepares the comprehensive plan "
     "and examines requests for rezoning and special use permits.\n\nTalk to the department before you buy land or start "
     "a project, so that you know the rules for the property.",
     ["Zoning permits", "Rezoning and special use permits", "Subdivision plats", "Comprehensive plan", "Floodplain information"]),
    ("building-inspections", "Building Inspections", "department", "permits", "robin-delgado", "0135", HOURS,
     "Building Inspections issues building permits and inspects construction, so that buildings are safe.",
     "The department applies the Virginia Uniform Statewide Building Code. You need a permit for most new buildings, "
     "additions, decks, and electrical, plumbing and mechanical work.\n\nRequest an inspection at least one business day before "
     "the date that you need.",
     ["Building permits", "Inspections", "Certificates of occupancy", "Permits for manufactured homes"]),
    ("sheriff", "Sheriff's Office", "constitutional officer", "sheriff", "sam-whitaker", "0140", "Open at all hours",
     "The Sheriff's Office keeps the peace, answers calls for help and provides security for the courts.",
     "The Sheriff is an elected constitutional officer. Deputies patrol the county at all hours.\n\nFor an emergency, "
     "call 911. For other matters, call the office.",
     ["Patrol and calls for help", "Court security", "Civil process", "Community programs", "Citizens academy"]),
    ("emergency-services", "Emergency Services", "department", "fire-rescue", "kerry-nguyen", "0145", HOURS,
     "Emergency Services supports the volunteer fire and rescue companies, and prepares the County for disasters.",
     "The department coordinates the volunteer fire and rescue companies. It also manages the emergency operations plan "
     "and the emergency alerts of the County.\n\nRegister for alerts, so that you get warnings about storms, floods and road closures.",
     ["Fire and rescue coordination", "Emergency management", "Emergency alerts", "Outdoor fire permits", "Smoke alarm program"]),
    ("social-services", "Social Services", "department", "social-services", "dana-mercer", "0150", HOURS,
     "Social Services helps families and individuals with food, health care, energy bills, child care and protection.",
     "The department gives benefits and services that the state and federal programs pay for. Staff can help you "
     "complete an application.\n\nTo report the abuse or neglect of a child or an adult, call the department or the state hotline.",
     ["Food assistance", "Medicaid", "Energy assistance", "Child care assistance", "Child and adult protective services"]),
    ("parks-and-recreation", "Parks and Recreation", "department", "parks", "lee-barrows", "0155", HOURS,
     "Parks and Recreation manages the county parks and offers sports, programs and events for all ages.",
     "The department manages Mill Pond Park, Courthouse Green and the Pine Ridge Trail. It offers youth sports, "
     "summer programs and community events.\n\nYou can rent a picnic shelter or the community room for a private event.",
     ["Youth sports", "Park shelters and the community room", "Summer programs", "Community events", "Trails"]),
    ("solid-waste", "Solid Waste and Recycling", "department", "trash", "terry-calloway", "0160",
     "Convenience centers: Tuesday to Sunday, 7:00 a.m. to 7:00 p.m.",
     "Solid Waste and Recycling operates the convenience centers, where residents bring trash and recycling.",
     "The County has four convenience centers. Residents bring household trash, recycling, yard waste and large items.\n\n"
     "The County does not collect trash at homes. Private companies offer collection for a fee.",
     ["Convenience centers", "Recycling", "Household hazardous waste days", "Large items and appliances", "Litter control"]),
    ("economic-development", "Economic Development", "department", "community", "jesse-moreau", "0165", HOURS,
     "Economic Development helps businesses start, grow and come to QDT County.",
     "The department works with businesses, farms and landowners. It keeps a list of available sites and buildings, "
     "and helps businesses with state and local incentives.\n\nThe department also leads the broadband plan of the County.",
     ["Available sites and buildings", "Business incentives", "Small business help", "Farms and forests", "Broadband"]),
    ("elections", "Voter Registration and Elections", "department", "elections", "shawn-patel", "0170", HOURS,
     "The office of the General Registrar registers voters and manages elections in the County.",
     "The office registers voters, keeps the list of voters and trains the election officers. The Electoral Board "
     "supervises the elections.\n\nThis demonstration site gives no real election information. For real elections in "
     "Virginia, use the website of the Virginia Department of Elections.",
     ["Voter registration", "Absentee voting", "Election officers", "Polling places"]),
]

# ------------------------------------------------------------------ meetings
BOARD_ITEMS = [
    ("Contract for the new radio system for emergency services", "emergency-services",
     "Staff recommends a contract for new radios for the fire and rescue companies and the Sheriff's Office."),
    ("Budget amendment for the convenience centers", "solid-waste",
     "The amendment moves money to the repair of the compactor at the Mill convenience center."),
    ("Appointment to the Planning Commission", "administration",
     "The term of the member for the River District ends this month."),
    ("Resolution to support the broadband grant application", "economic-development",
     "The grant would bring high-speed internet to approximately 1,200 homes."),
    ("Audit firm for the Fiscal Year 2027 audit", "administration",
     "Staff recommends the firm with the best score in the request for proposals."),
    ("Agreement with the volunteer fire companies", "emergency-services",
     "The agreement sets the annual money for each company, and the reports that the County needs."),
    ("Roof repair at the County Administration Building", "administration",
     "Staff asks for permission to request bids for the repair of the roof."),
    ("Special use permit for the Mill Creek solar facility", "planning-and-zoning",
     "The applicant asks for a permit for a solar facility on 180 acres in the Mill District."),
    ("Changes to the fee schedule", "administration",
     "Staff proposes new fees for building permits and park shelters."),
    ("Report on the comprehensive plan update", "planning-and-zoning",
     "The Planning Commission gives the results of the community workshops."),
    ("Courthouse water system rates", "administration",
     "Staff proposes a rate increase of 3 percent to pay for the repair of the water tank."),
    ("Plan for the Fiscal Year 2028 budget", "administration",
     "The County Administrator gives the schedule and the main questions for the next budget."),
]
PLANNING_ITEMS = [
    ("Rezoning request: 12 acres on Pine Ridge Road", "Agricultural to residential, for six homes."),
    ("Changes to the rules for accessory buildings", "The changes increase the size limit for sheds and garages."),
    ("Special use permit for the Mill Creek solar facility", "A solar facility on 180 acres in the Mill District."),
    ("Subdivision plat: River Bend lots 1 to 4", "Four lots on River Bend Road."),
    ("Comprehensive plan: community workshop results", "Staff gives the results of the workshops."),
    ("Changes to the rules for signs", "The changes add rules for electronic signs."),
    ("Rezoning request: Courthouse Square office", "Residential to business, for an office."),
    ("Rules for short-term rentals", "The commission examines rules for rentals of fewer than 30 days."),
    ("Changes to the zoning ordinance: farm stands", "The changes let farms sell their products on site."),
    ("Comprehensive plan: draft chapter on farms and forests", "Staff gives the draft chapter."),
    ("Subdivision plat: Fields Road family division", "One new lot for a family member."),
    ("Work plan for 2027", "The commission sets its main tasks for the year."),
]
LOCATION_BOARD = "Board Room, County Administration Building, 100 Courthouse Square"
LOCATION_PLANNING = "Community Room, County Administration Building, 100 Courthouse Square"

# ------------------------------------------------------------------ documents
# (file name, title, type, department, date, summary)
DOCUMENTS = [
    ("adopted-budget-fy2027", "Adopted Budget, Fiscal Year 2027", "Budget", "administration", "2026-06-18",
     "The budget that the Board of Supervisors adopted for July 1, 2026, to June 30, 2027."),
    ("capital-improvement-plan-fy2027-2031", "Capital Improvement Plan, Fiscal Years 2027 to 2031", "Plan", "administration",
     "2026-06-18", "The plan for large repairs and new equipment in the next five years."),
    ("annual-financial-report-fy2026", "Annual Financial Report, Fiscal Year 2026", "Report", "administration", "2026-11-30",
     "A summary of the revenue, the expenses and the audit of Fiscal Year 2026."),
    ("fee-schedule-2027", "Fee Schedule, 2027", "Fee schedule", "administration", "2026-12-17",
     "The fees of the County for permits, rentals, copies and other services."),
    ("board-rules-of-procedure", "Rules of Procedure of the Board of Supervisors", "Policy", "administration", "2026-01-08",
     "The rules that the Board of Supervisors uses for its meetings."),
    ("strategic-plan-2026-2030", "Strategic Plan, 2026 to 2030", "Plan", "administration", "2026-03-19",
     "The goals of the County for the next five years."),
    ("foia-policy", "Public Records Policy", "Policy", "administration", "2025-07-01",
     "How the County answers requests for public records under the Virginia Freedom of Information Act."),
    ("foia-request-form", "Request for Public Records", "Form", "administration", "2025-07-01",
     "A form to request public records. You can also make a request by email, by telephone or in person."),
    ("annual-report-2026", "Annual Report, 2026", "Report", "administration", "2026-12-17",
     "The main results of the County departments in 2026."),
    ("comprehensive-plan-summary", "Comprehensive Plan Summary", "Plan", "planning-and-zoning", "2025-10-16",
     "A summary of the comprehensive plan: land use, roads, farms and forests, and public facilities."),
    ("zoning-ordinance", "Zoning Ordinance", "Ordinance", "planning-and-zoning", "2026-09-17",
     "The zoning districts of the County and the rules for each district."),
    ("subdivision-ordinance", "Subdivision Ordinance", "Ordinance", "planning-and-zoning", "2024-05-16",
     "The rules for the division of land into lots."),
    ("zoning-permit-application", "Zoning Permit Application", "Form", "planning-and-zoning", "2026-01-08",
     "Use this form for a zoning permit for a new building, an addition or a change of use."),
    ("special-use-permit-application", "Special Use Permit Application", "Form", "planning-and-zoning", "2026-01-08",
     "Use this form to request a special use permit."),
    ("district-map", "Map of the Supervisor Districts", "Map", "planning-and-zoning", "2026-01-08",
     "The five districts of the Board of Supervisors."),
    ("building-permit-application", "Building Permit Application", "Form", "building-inspections", "2026-01-08",
     "Use this form for a building, electrical, plumbing or mechanical permit."),
    ("inspection-request-form", "Inspection Request", "Form", "building-inspections", "2026-01-08",
     "Use this form to request an inspection of permitted work."),
    ("building-permit-fees", "Building Permit Fees", "Fee schedule", "building-inspections", "2026-12-17",
     "The fees for building permits and inspections."),
    ("land-use-application", "Land Use Program Application", "Form", "commissioner-of-the-revenue", "2026-01-08",
     "Use this form to apply for the land use program for farms and forests."),
    ("tax-relief-application", "Tax Relief Application for Older Residents and Residents with Disabilities", "Form",
     "commissioner-of-the-revenue", "2026-01-08", "Use this form to apply for real estate tax relief."),
    ("business-license-application", "Business License Application", "Form", "commissioner-of-the-revenue", "2026-01-08",
     "Use this form to apply for a business license, or to renew a license."),
    ("personal-property-tax-guide", "Guide to Personal Property Tax", "Guide", "commissioner-of-the-revenue", "2026-02-02",
     "How the County assesses cars, trucks, boats and trailers, and how to tell the County about a change."),
    ("payment-options", "How to Pay Your Taxes", "Guide", "treasurer", "2026-02-02",
     "The ways to pay real estate and personal property taxes."),
    ("dog-license-application", "Dog License Application", "Form", "treasurer", "2026-12-01",
     "Use this form to buy a dog license for 2027."),
    ("citizens-academy-application", "Citizens Academy Application", "Form", "sheriff", "2026-10-20",
     "Use this form to apply for the citizens academy of the Sheriff's Office."),
    ("sheriff-annual-report-2025", "Sheriff's Office Annual Report, 2025", "Report", "sheriff", "2026-03-05",
     "The calls for help, the arrests and the community programs of the Sheriff's Office in 2025."),
    ("emergency-operations-plan-summary", "Emergency Operations Plan Summary", "Plan", "emergency-services", "2025-11-20",
     "How the County prepares for, responds to and recovers from disasters."),
    ("hazard-mitigation-summary", "Hazard Mitigation Plan Summary", "Plan", "emergency-services", "2025-11-20",
     "The natural hazards in the County, and the actions that decrease the risk."),
    ("outdoor-fire-permit", "Outdoor Fire Permit Application", "Form", "emergency-services", "2026-01-08",
     "Use this form for a permit for a large outdoor fire."),
    ("social-services-guide", "Guide to the Programs of Social Services", "Guide", "social-services", "2026-04-01",
     "The programs of the Department of Social Services, and how to apply."),
    ("energy-assistance-guide", "Energy Assistance Guide", "Guide", "social-services", "2026-10-01",
     "Help with heat and cooling bills for families with low incomes."),
    ("park-rules", "Park Rules", "Policy", "parks-and-recreation", "2026-04-16",
     "The rules for the county parks and trails."),
    ("facility-rental-application", "Park Shelter and Community Room Rental Application", "Form", "parks-and-recreation",
     "2026-04-16", "Use this form to rent a park shelter or the community room."),
    ("youth-sports-registration", "Youth Sports Registration Form", "Form", "parks-and-recreation", "2026-12-15",
     "Use this form to register a child for baseball, softball or soccer."),
    ("convenience-center-guide", "Convenience Center Guide", "Guide", "solid-waste", "2026-07-01",
     "The places, hours and rules of the four convenience centers."),
    ("recycling-guide", "Recycling Guide", "Guide", "solid-waste", "2026-07-01",
     "What you can recycle at the convenience centers, and how to prepare it."),
    ("available-sites", "Available Sites and Buildings", "Report", "economic-development", "2026-09-15",
     "Sites and buildings for sale or for lease in the County."),
    ("business-incentives-guide", "Business Incentives Guide", "Guide", "economic-development", "2026-05-01",
     "The local and state incentives for new and larger businesses."),
    ("broadband-plan", "Broadband Plan", "Plan", "economic-development", "2026-08-20",
     "The plan to bring high-speed internet to each home and business in the County."),
    ("election-officer-application", "Election Officer Application", "Form", "elections", "2026-01-08",
     "Use this form to apply to work as an election officer."),
]

FORM_FIELDS = {
    "foia-request-form": ["Name", "Address", "Telephone", "Email", "Records that you request", "Format (paper or electronic)"],
    "zoning-permit-application": ["Owner name", "Property address", "Tax map number", "Zoning district", "Description of the project", "Size of the building (square feet)"],
    "special-use-permit-application": ["Applicant name", "Property address", "Tax map number", "Use that you request", "Reasons for the request"],
    "building-permit-application": ["Owner name", "Property address", "Contractor and license number", "Type of work", "Value of the work", "Size (square feet)"],
    "inspection-request-form": ["Permit number", "Property address", "Type of inspection", "Date that you need", "Contact telephone"],
    "land-use-application": ["Owner name", "Tax map number", "Acres in farms", "Acres in forests", "Products of the land"],
    "tax-relief-application": ["Name", "Address", "Date of birth", "Total household income", "Total household assets"],
    "business-license-application": ["Business name", "Owner name", "Business address", "Type of business", "Gross receipts of last year"],
    "dog-license-application": ["Owner name", "Address", "Name of the dog", "Breed and color", "Date of the rabies vaccination"],
    "citizens-academy-application": ["Name", "Address", "Telephone", "Email", "Reason for your interest"],
    "outdoor-fire-permit": ["Name", "Property address", "Material to burn", "Size of the pile", "Dates"],
    "facility-rental-application": ["Name", "Telephone", "Facility", "Date and time", "Number of guests", "Type of event"],
    "youth-sports-registration": ["Name of the child", "Age", "Sport", "Parent or guardian", "Telephone", "Emergency contact"],
    "election-officer-application": ["Name", "Address", "Telephone", "Email", "Languages that you speak"],
}

# -------------------------------------------------------------------- events
# (file name, title, start, end, location, department, cost, summary)
EVENTS = [
    ("christmas-tree-drop-off", "Christmas tree drop-off", "2026-12-26T07:00:00-05:00", "2027-01-15T19:00:00-05:00",
     "All four convenience centers", "solid-waste", "Free",
     "Bring your natural Christmas tree to a convenience center. The County makes mulch from the trees."),
    ("youth-baseball-registration", "Youth baseball and softball registration", "2027-01-16T09:00:00-05:00",
     "2027-02-28T17:00:00-05:00", "Parks and Recreation office, and online", "parks-and-recreation", "$35 for each child",
     "Register children from 5 to 14 years old for the spring season."),
    ("budget-town-hall", "Budget town hall", "2027-02-09T18:00:00-05:00", "2027-02-09T19:30:00-05:00",
     "Board Room, County Administration Building", "administration", "Free",
     "Tell the Board of Supervisors what is important to you in the Fiscal Year 2028 budget."),
    ("tax-help-day", "Tax relief help day", "2027-02-20T09:00:00-05:00", "2027-02-20T13:00:00-05:00",
     "Commissioner of the Revenue office", "commissioner-of-the-revenue", "Free",
     "Staff help older residents and residents with disabilities to apply for real estate tax relief."),
    ("senior-scams-talk", "Lunch and talk: how to stop scams", "2027-02-25T11:30:00-05:00", "2027-02-25T13:00:00-05:00",
     "Community Room, County Administration Building", "social-services", "Free, with lunch",
     "Learn about telephone, email and mail scams that target older residents."),
    ("emergency-preparedness-fair", "Emergency preparedness fair", "2027-03-06T10:00:00-05:00", "2027-03-06T14:00:00-05:00",
     "Courthouse Green", "emergency-services", "Free",
     "Meet the fire and rescue companies, and get a free emergency kit for your home."),
    ("small-business-workshop", "Small business workshop", "2027-03-11T18:00:00-05:00", "2027-03-11T20:00:00-05:00",
     "Community Room, County Administration Building", "economic-development", "Free",
     "Learn how to start a business, get a license and find money for your business."),
    ("comprehensive-plan-workshop", "Comprehensive plan community workshop", "2027-03-16T18:30:00-04:00",
     "2027-03-16T20:30:00-04:00", "Community Room, County Administration Building", "planning-and-zoning", "Free",
     "Help the Planning Commission write the chapter on farms and forests."),
    ("election-officer-class", "Class for new election officers", "2027-03-24T09:00:00-04:00", "2027-03-24T12:00:00-04:00",
     "Community Room, County Administration Building", "elections", "Free",
     "A class for residents who want to work as election officers."),
    ("spring-cleanup-week", "Spring cleanup week", "2027-04-05T07:00:00-04:00", "2027-04-10T19:00:00-04:00",
     "All four convenience centers", "solid-waste", "Free for residents",
     "Bring large items, tires and appliances to a convenience center with no fee."),
    ("household-hazardous-waste-day", "Household hazardous waste day", "2027-04-17T08:00:00-04:00",
     "2027-04-17T12:00:00-04:00", "Mill convenience center", "solid-waste", "Free for residents",
     "Bring paint, oil, batteries, chemicals and pesticides for safe disposal."),
    ("arbor-day-trees", "Arbor Day tree giveaway", "2027-04-30T09:00:00-04:00", "2027-04-30T12:00:00-04:00",
     "Courthouse Green", "parks-and-recreation", "Free",
     "Get a free young tree for your yard, while the supply lasts."),
    ("farmers-market-opening", "Farmers market opening day", "2027-05-01T08:00:00-04:00", "2027-05-01T12:00:00-04:00",
     "Courthouse Green", "economic-development", "Free",
     "Buy fresh food and plants from farms in the County. The market is open each Saturday until October."),
    ("fishing-day", "Family fishing day at Mill Pond Park", "2027-06-05T08:00:00-04:00", "2027-06-05T12:00:00-04:00",
     "Mill Pond Park", "parks-and-recreation", "Free",
     "Bring the family to fish at the pond. The department lends poles and bait."),
    ("summer-concert", "Concert on Courthouse Green", "2027-06-12T18:00:00-04:00", "2027-06-12T20:00:00-04:00",
     "Courthouse Green", "parks-and-recreation", "Free",
     "The first concert of the summer series. Bring a chair or a blanket."),
]

# ---------------------------------------------------------------------- news
# (file name, title, kind, date, department, summary, body, expiry or "", publish or "")
NEWS = [
    ("public-hearing-water-rates", "Public hearing on the Courthouse water system rates", "notice", "2027-01-15",
     "administration", "The Board of Supervisors holds a public hearing on February 18, 2027, at 7:00 p.m.",
     "The Board of Supervisors holds a public hearing on a proposed rate increase of 3 percent for the Courthouse water system. "
     "The hearing is on Thursday, February 18, 2027, at 7:00 p.m., in the Board Room of the County Administration Building.\n\n"
     "The proposal is available at the office of the County Administrator and in the document center. "
     "You can speak at the hearing, or send written comments to the County Administrator before the hearing.",
     "2027-02-19", "2027-01-15"),
    ("youth-baseball-registration-opens", "Youth baseball and softball registration opens January 16", "news", "2027-01-04",
     "parks-and-recreation", "Register children from 5 to 14 years old for the spring season.",
     "Parks and Recreation opens the registration for the spring season on January 16. The season starts in April.\n\n"
     "The fee is $35 for each child. The department gives help with the fee to families who need it.",
     "", "2027-01-04"),
    ("new-years-day-closure", "County offices close for New Year's Day", "news", "2026-12-28", "administration",
     "County offices close on Friday, January 1, 2027.",
     "All County offices close on Friday, January 1, 2027. They open again on Monday, January 4. "
     "The convenience centers also close on January 1.\n\nFor an emergency, call 911.", "", ""),
    ("dog-licenses-2027", "2027 dog licenses are on sale", "news", "2026-12-22", "treasurer",
     "Buy a 2027 dog license from the Treasurer before January 31.",
     "Each dog that is four months old or older needs a license. The license costs $10 for a dog that is spayed or neutered, "
     "and $15 for other dogs.\n\nBring the rabies certificate of your dog to the Treasurer's office. You can also send the "
     "application and the certificate by mail.", "", ""),
    ("winter-weather-alerts", "Winter weather: get alerts from the County", "news", "2026-12-21", "emergency-services",
     "Register for emergency alerts, so that you know about storms and road closures.",
     "Snow and ice can close roads and stop electric power. The County sends alerts by text message, email and telephone.\n\n"
     "Register for alerts on the emergency alerts page. Keep food, water, medicine and batteries for three days in your home.",
     "", ""),
    ("bridge-work-mill-creek-road", "Mill Creek Road bridge work starts January 4", "news", "2026-12-20", "administration",
     "Expect delays on Mill Creek Road from January 4 to June 30, 2027.",
     "The Virginia Department of Transportation replaces the bridge on Mill Creek Road over Mill Creek. "
     "One lane stays open, with a traffic signal.\n\nExpect delays of up to 10 minutes. School buses and emergency vehicles can use the bridge.",
     "", ""),
    ("radio-system-contract", "Board approves a new radio system for emergency services", "press release", "2026-12-18",
     "administration", "The new radios let fire, rescue and the Sheriff's Office talk on one system.",
     "At its meeting on December 17, the Board of Supervisors approved a contract for a new radio system. "
     "The system covers all of the County, also the areas near the river where the old system did not operate well.\n\n"
     "The new system starts in the fall of 2027.", "", ""),
    ("zoning-ordinance-hearing", "Public hearing on changes to the zoning ordinance", "notice", "2026-12-15", "planning-and-zoning",
     "The Planning Commission holds a public hearing on January 12, 2027, at 7:00 p.m.",
     "The Planning Commission holds a public hearing on changes to the rules for accessory buildings and farm stands. "
     "The hearing is on Tuesday, January 12, 2027, at 7:00 p.m., in the Community Room of the County Administration Building.\n\n"
     "The proposed text is in the document center and at the Planning and Zoning office.", "2027-01-13", ""),
    ("roof-repair-bids", "Request for bids: roof repair at the County Administration Building", "notice", "2026-12-10",
     "administration", "Bids are due on January 20, 2027, at 2:00 p.m.",
     "The County requests bids for the repair of the roof of the County Administration Building. "
     "Get the bid documents from the office of the County Administrator.\n\nBids are due on Wednesday, January 20, 2027, at 2:00 p.m. "
     "The County opens the bids in public at that time.", "2027-01-21", ""),
    ("food-drive", "Holiday food drive at Social Services", "news", "2026-12-04", "social-services",
     "Bring food that does not spoil to the Social Services office until December 23.",
     "The Department of Social Services collects food for families in the County. Bring canned food, rice, pasta and cereal.\n\n"
     "The office accepts food from 8:30 a.m. to 5:00 p.m. on business days until December 23.", "", ""),
    ("convenience-center-holiday-hours", "Holiday hours at the convenience centers", "news", "2026-12-02", "solid-waste",
     "The convenience centers close on December 24, December 25 and January 1.",
     "All four convenience centers close on December 24, December 25 and January 1. On the other days, the normal hours apply.\n\n"
     "Bring cardboard boxes flat, so that the containers hold more.", "", ""),
    ("treasurer-extended-hours", "Treasurer opens longer before the tax due date", "news", "2026-12-01", "treasurer",
     "The Treasurer's office stays open until 6:30 p.m. from December 1 to December 4.",
     "Real estate and personal property taxes are due on December 5. The Treasurer's office stays open until 6:30 p.m. "
     "from December 1 to December 4.\n\nYou can also pay by mail or online.", "", ""),
    ("broadband-grant", "County receives a broadband grant", "press release", "2026-11-30", "economic-development",
     "The grant brings high-speed internet to approximately 1,200 homes and businesses.",
     "The County and its internet partner received a state grant for broadband. The project brings high-speed internet "
     "to approximately 1,200 homes and businesses in the Pine, River and Fields districts.\n\nThe work starts in the spring of 2027, "
     "and ends in two years.", "", ""),
    ("special-meeting-notice", "Notice of a special meeting of the Planning Commission", "notice", "2026-11-24",
     "planning-and-zoning", "The Planning Commission holds a work session on December 1, 2026, at 6:00 p.m.",
     "The Planning Commission holds a work session on the comprehensive plan on Tuesday, December 1, 2026, at 6:00 p.m., "
     "in the Community Room. The commission takes no votes at a work session.", "2026-12-02", ""),
    ("thanksgiving-closure", "County offices close for Thanksgiving", "news", "2026-11-20", "administration",
     "County offices close from November 25 to November 27.",
     "All County offices close on November 25, November 26 and November 27. The convenience centers close on November 26.", "", ""),
    ("solar-facility-hearing", "Public hearing on the Mill Creek solar facility", "notice", "2026-11-18", "planning-and-zoning",
     "The Board of Supervisors holds a public hearing on January 21, 2027, at 7:00 p.m.",
     "The Board of Supervisors holds a public hearing on a special use permit for a solar facility on 180 acres in the Mill District. "
     "The hearing is on Thursday, January 21, 2027, at 7:00 p.m., in the Board Room.\n\n"
     "The application and the staff report are at the Planning and Zoning office.", "2027-01-22", ""),
    ("boil-water-lifted", "Boil water notice ends for the Courthouse water system", "news", "2026-11-12", "administration",
     "The water of the Courthouse water system is safe to drink again.",
     "Tests show that the water of the Courthouse water system is safe. You do not have to boil the water any more.\n\n"
     "Run the cold water tap for two minutes before you use the water.", "", ""),
    ("boil-water-notice", "Boil water notice for the Courthouse water system", "news", "2026-11-10", "administration",
     "Boil the water before you drink it, until the County tells you that the water is safe.",
     "A break in a water main decreased the pressure in the Courthouse water system. Boil the water for one minute before "
     "you drink it or cook with it.\n\nThe County tells you when tests show that the water is safe.", "", ""),
    ("hazardous-waste-results", "Residents bring 9 tons of hazardous waste", "news", "2026-10-28", "solid-waste",
     "The fall household hazardous waste day collected 9 tons of paint, oil and chemicals.",
     "Thank you to the 412 households who came to the fall household hazardous waste day. The next collection day is on April 17, 2027.", "", ""),
    ("citizens-academy", "Sheriff's Office starts a citizens academy", "press release", "2026-10-20", "sheriff",
     "Residents can learn how deputies work in a free class of eight weeks.",
     "The citizens academy meets each Thursday evening for eight weeks. Residents learn about patrol, investigations, "
     "court security and the 911 center.\n\nThe class is free. Apply with the form in the document center.", "", ""),
    ("fire-prevention-open-house", "Fire prevention open house", "news", "2026-10-14", "emergency-services",
     "Visit a fire station and get a free smoke alarm.",
     "The volunteer fire companies open their stations to the public on October 17. Children can see the fire trucks, "
     "and families can get a free smoke alarm.", "", ""),
    ("fall-soccer", "Fall soccer schedule is available", "news", "2026-10-06", "parks-and-recreation",
     "The game schedule of the fall soccer season is available.",
     "The fall soccer season has 18 teams. Games are on Saturday mornings at Mill Pond Park.", "", ""),
    ("land-use-deadline", "Land use program applications are due November 1", "news", "2026-10-02",
     "commissioner-of-the-revenue", "Owners of farms and forests can apply for the land use program until November 1.",
     "The land use program decreases the tax on land that is in farms or forests. New applications are due on November 1.\n\n"
     "The application is in the document center.", "", ""),
    ("new-website-work", "The County starts work on a new website", "news", "2026-09-30", "administration",
     "The new site puts the most frequent tasks first, and works well on phones.",
     "The County starts work on a new website. The new site puts the most frequent tasks first. It is accessible, "
     "and it works well on phones.\n\nTell us what you look for most on the site. Use the contact form or call the "
     "office of the County Administrator.", "", ""),
    ("gravel-bids", "Request for bids: gravel for the convenience centers", "notice", "2026-09-24", "solid-waste",
     "Bids are due on October 15, 2026, at 2:00 p.m.",
     "The County requests bids for gravel for the four convenience centers. Bids are due on October 15, 2026, at 2:00 p.m.",
     "2026-10-16", ""),
    ("audit-firm", "Board selects the audit firm for Fiscal Year 2027", "press release", "2026-09-17", "administration",
     "The Board of Supervisors approved a contract with an audit firm for three years.",
     "The Board of Supervisors approved a contract with an independent audit firm. The firm examines the finances of the "
     "County each year for three years.", "", ""),
    ("available-sites-list", "Economic Development publishes a list of available sites", "news", "2026-09-15",
     "economic-development", "The list shows land and buildings for sale or for lease.",
     "The list of available sites and buildings is in the document center. Owners can add their property to the list "
     "at no cost.", "", ""),
    ("school-traffic-safety", "Back-to-school traffic safety", "news", "2026-09-10", "sheriff",
     "Stop for school buses, and drive slowly near schools.",
     "School buses are on the roads again. Stop when a school bus stops and shows its red lights. Drive slowly near the schools.", "", ""),
    ("labor-day-closure", "County offices close for Labor Day", "news", "2026-09-02", "administration",
     "County offices close on Monday, September 7.",
     "All County offices close on Monday, September 7. The convenience centers stay open.", "", ""),
    ("summer-concerts-end", "Thank you for the summer concerts", "news", "2026-08-27", "parks-and-recreation",
     "More than 1,500 people came to the summer concerts on Courthouse Green.",
     "Thank you to all the people who came to the summer concerts. The series starts again in June 2027.", "", ""),
]

# --------------------------------------------------------------------- jobs
# (file name, title, department, type, pay, closes, summary, duties)
JOBS = [
    ("deputy-sheriff", "Deputy Sheriff", "sheriff", "Full time", "$47,500 to $52,000 a year", "2027-02-28",
     "Patrol the county, answer calls for help and protect the courts.",
     ["Patrol the roads of the county", "Answer calls for help", "Write reports", "Provide security for the courts"]),
    ("account-clerk", "Account Clerk", "treasurer", "Full time", "$36,000 to $40,000 a year", "2027-01-29",
     "Collect tax payments and help residents at the counter of the Treasurer's office.",
     ["Accept tax payments", "Answer questions about tax bills", "Record payments", "Prepare bank deposits"]),
    ("recreation-assistant", "Recreation Program Assistant", "parks-and-recreation", "Part time", "$15.50 an hour",
     "2027-03-15", "Help with youth sports and summer programs, on evenings and weekends.",
     ["Supervise youth sports", "Prepare the fields", "Help at events", "Keep attendance records"]),
    ("equipment-operator", "Equipment Operator", "solid-waste", "Full time", "$38,000 to $43,000 a year", "2027-06-30",
     "Operate the trucks and equipment of the convenience centers. Open until the job is filled.",
     ["Drive the container trucks", "Operate the compactors", "Keep the convenience centers clean", "Help residents"]),
]

# -------------------------------------------------------------------- alerts
# (file name, title, level, publish, expiry, link)
ALERTS = [
    ("new-years-day", "County offices close on Friday, January 1, for New Year's Day. They open again on Monday, January 4.",
     "info", "2026-12-28T08:00:00-05:00", "2027-01-04T08:00:00-05:00", "/news/new-years-day-closure/"),
    ("mill-creek-bridge", "Mill Creek Road bridge work: expect delays from January 4 to June 30, 2027.", "warning",
     "2026-12-20T08:00:00-05:00", "2027-07-01T00:00:00-04:00", "/news/bridge-work-mill-creek-road/"),
    ("boil-water", "Boil water notice for the Courthouse water system. Boil the water before you drink it.", "emergency",
     "2026-11-10T09:00:00-05:00", "2026-11-12T12:00:00-05:00", "/news/boil-water-notice/"),
]

# --------------------------------------------------------------------- pages
# (path under content, title, summary, body, weight)
PAGES = [
    ("about/_index.md", "About QDT County", "QDT County is a fictional rural county in Virginia.",
     "QDT County is a rural county with farms, forests and small towns. The county seat is QDT Courthouse.\n\n"
     "The County has approximately 11,200 people and 491 square miles of land. Farms and forests cover most of the land.\n\n"
     "QDT County is not a real place. This site is a demonstration of a county website.", 10),
    ("about/history.md", "History", "The invented history of QDT County.",
     "This history is invented for the demonstration.\n\nThe first farms in the area grew tobacco, corn and wheat. "
     "The courthouse village grew at the crossroads of two old roads.\n\nToday, the county has farms, forests, "
     "small businesses, and more people each year who work from home.", 20),
    ("about/county-facts.md", "County facts", "Numbers about QDT County.",
     "These numbers are invented for the demonstration.\n\n| Fact | Value |\n| --- | --- |\n| Population | 11,204 |\n"
     "| Land area | 491 square miles |\n| Households | 4,310 |\n| Farms | 212 |\n| Forest land | 61 percent |\n"
     "| County seat | QDT Courthouse |", 30),
    ("about/maps.md", "Maps", "The map of the five supervisor districts.",
     "QDT County has five supervisor districts: Courthouse, Mill, Pine, River and Fields. "
     "Each district elects one member of the Board of Supervisors.\n\nThe map of the districts is also in the document center.", 40),
    ("about/elected-officials.md", "Elected officials", "The people that the voters of the County elect.",
     "The voters of the County elect the members of the Board of Supervisors and five constitutional officers.\n\n"
     "The constitutional officers are the Sheriff, the Commissioner of the Revenue, the Treasurer, the Commonwealth's "
     "Attorney and the Clerk of the Circuit Court.", 50),
    ("residents/_index.md", "Residents", "Services for the residents of QDT County.",
     "Find the services that residents use most: taxes, permits, trash and recycling, alerts and public records.", 10),
    ("residents/taxes-and-payments.md", "Taxes and payments", "How to pay your taxes and other bills.",
     "Real estate and personal property taxes are due on June 5 and December 5.\n\n"
     "You can pay in four ways:\n\n1. Pay online with the payment service of the County.\n2. Send a check by mail to the Treasurer.\n"
     "3. Pay at the Treasurer's office.\n4. Put a check in the drop box at the County Administration Building.\n\n"
     "The Commissioner of the Revenue assesses the value of personal property. The Treasurer sends the bills.", 20),
    ("residents/permits.md", "Permits", "The permits that you can need for a project.",
     "Talk to Planning and Zoning before you start a project. Then get the permits in this order:\n\n"
     "1. Get a zoning permit from Planning and Zoning.\n2. Get a building permit from Building Inspections.\n"
     "3. Request the inspections during the work.\n4. Get a certificate of occupancy before you use a new building.\n\n"
     "The application forms are in the document center.", 30),
    ("residents/trash-and-recycling.md", "Trash and recycling", "The convenience centers, the hours and the rules.",
     "The County has four convenience centers. They are open Tuesday to Sunday, from 7:00 a.m. to 7:00 p.m.\n\n"
     "| Center | Address |\n| --- | --- |\n| Courthouse | 20 Landfill Road |\n| Mill | 410 Mill Creek Road |\n"
     "| Pine | 88 Pine Ridge Road |\n| River | 1500 River Bend Road |\n\n"
     "Bring household trash in closed bags. Put recycling in the marked containers.", 40),
    ("residents/alerts.md", "Emergency alerts", "Get alerts about storms, floods and road closures.",
     "The County sends emergency alerts by text message, email and telephone. Register for alerts with the alert service "
     "of the County.\n\nIn this demonstration, the alert service is not real.", 50),
    ("residents/questions.md", "Questions and answers", "Answers to frequent questions.",
     "**When are taxes due?** On June 5 and December 5.\n\n**Does the County collect trash at my home?** No. "
     "Bring your trash to a convenience center, or hire a private company.\n\n**How do I request public records?** "
     "Use the form in the document center, or contact the FOIA Officer.", 60),
    ("residents/telephone-numbers.md", "Telephone numbers", "The telephone numbers of the County offices.",
     "For an emergency, call 911.\n\nThe list of the departments has the telephone number of each office.", 70),
    ("government/_index.md", "Government", "The Board of Supervisors, the departments and the constitutional officers.",
     "The Board of Supervisors makes the policies and adopts the budget of the County. The County Administrator "
     "manages the departments.", 20),
    ("government/board-of-supervisors.md", "Board of Supervisors", "The five members of the Board, and its meetings.",
     "The Board of Supervisors has five members. The voters of each district elect one member for a term of four years.\n\n"
     "The Board meets on the third Thursday of each month at 7:00 p.m., in the Board Room of the County Administration Building. "
     "The agendas and minutes are on the meetings page.", 10),
    ("government/constitutional-officers.md", "Constitutional officers", "The officers that the Constitution of Virginia sets.",
     "The constitutional officers are elected. They are the Sheriff, the Commissioner of the Revenue, the Treasurer, "
     "the Commonwealth's Attorney and the Clerk of the Circuit Court.", 30),
    ("government/budget.md", "Budget and finance", "The budget, the audit and the financial reports of the County.",
     "The fiscal year of the County starts on July 1. The County Administrator proposes a budget in March, "
     "and the Board of Supervisors adopts it in May.\n\nThe budget documents are in the document center.", 40),
    ("government/ordinances-and-policies.md", "Ordinances and policies", "The laws and policies of the County.",
     "The County Code has the ordinances of the County. The zoning and subdivision ordinances and the main policies "
     "are in the document center.", 50),
    ("business/_index.md", "Business", "Help for businesses, farms and landowners.",
     "QDT County has land, a skilled workforce and access to two main highways. Economic Development can help you start or grow a business.", 30),
    ("business/economic-development.md", "Economic development", "How the County helps businesses.",
     "Economic Development helps businesses find sites, apply for incentives and connect with state programs.", 10),
    ("business/available-sites.md", "Available sites", "Land and buildings for sale or for lease.",
     "The list of available sites and buildings is in the document center. Contact Economic Development for a tour.", 20),
    ("business/incentives.md", "Incentives", "Local and state incentives for businesses.",
     "The County and the state offer incentives for new jobs and new investment. The business incentives guide gives the details.", 30),
    ("business/farms-and-forests.md", "Farms and forests", "Help for farms and forest owners.",
     "Farms and forests cover most of the land of the County. The land use program decreases the tax on land in farms and forests.", 40),
    ("business/broadband.md", "Broadband", "The plan for high-speed internet in all of the County.",
     "The broadband plan brings high-speed internet to each home and business. The work in the Pine, River and Fields "
     "districts starts in the spring of 2027.", 50),
    ("visit/_index.md", "Visit", "Parks, trails, history and events in QDT County.",
     "Visit the parks, the trails, the courthouse village and the farmers market.", 40),
    ("visit/things-to-do.md", "Things to do", "Ideas for a visit to QDT County.",
     "Walk the Pine Ridge Trail, fish at Mill Pond Park and visit the farmers market on Saturday mornings in summer.", 10),
    ("visit/historic-sites.md", "Historic sites", "The historic courthouse village.",
     "The courthouse village has buildings from the 1800s. The sites on this page are invented for the demonstration.", 20),
    ("visit/parks-and-trails.md", "Parks and trails", "The county parks and trails.",
     "| Park | What it has |\n| --- | --- |\n| Mill Pond Park | Pond, fields, picnic shelters, playground |\n"
     "| Courthouse Green | Lawn, stage, farmers market |\n| Pine Ridge Trail | Trail of 6 miles in the forest |", 30),
    ("foia.md", "Public records (FOIA)", "Your rights under the Virginia Freedom of Information Act.",
     "The Virginia Freedom of Information Act gives you the right to see and copy public records. "
     "The County answers a request within five working days.\n\nSend your request to the FOIA Officer by mail, email, "
     "telephone or in person. The County can charge a fee for the cost to find and copy the records.", 80),
    ("accessibility.md", "Accessibility", "The accessibility statement of this site.",
     "This site follows the Web Content Accessibility Guidelines (WCAG) 2.2, Level AA.\n\n"
     "If a page or a document is difficult to use, tell us. Give the address of the page and the problem. "
     "We answer within five business days.", 90),
    ("privacy.md", "Privacy", "How this site uses your data.",
     "This demonstration site keeps no personal data. It uses no cookies that follow your visits, and no advertisements.", 95),
    ("contact.md", "Contact us", "The address, telephone number and hours of the County offices.",
     "County Administration Building, 100 Courthouse Square, QDT Courthouse, Virginia 00000.\n\n"
     "Telephone: (434) 555-0100. Hours: Monday to Friday, 8:30 a.m. to 5:00 p.m.\n\n"
     "In this demonstration, the address, the telephone numbers and the email addresses are not real.", 99),
    ("about-this-demo.md", "About this demonstration", "Who made this site, and why.",
     "Quantitative Data Technologies (QDT) made this site to show a modern, accessible county website. "
     "QDT County is fictional. All the people, meetings, documents and numbers are invented.\n\n"
     "The design uses patterns from county websites that won national awards. It does not copy their content.", 100),
]
