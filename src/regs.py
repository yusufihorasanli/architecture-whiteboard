"""Regulation cards sourced only from official government pages and policy documents."""

U = {
 "pdpl": "https://uaelegislation.gov.ae/en/legislations/1972",
 "ia": "https://csc.gov.ae/en/w/uae-information-assurance-standard",
 "ciip": "https://uaelegislation.gov.ae/en/policy/details/critical-information-infrastructure-protection-policy",
 "aida": "https://mediaoffice.ae/en/news/2026/june/14-06/mohammed-bin-rashid-approves-establishing-artificial-intelligence-and-data-authority",
 "cbai": "https://rulebook.centralbank.ae/en/rulebook/2-governance-and-accountability",
 "cbhuman": "https://rulebook.centralbank.ae/en/rulebook/7-human-oversight-and-consumer-protection",
 "cbsuspend": "https://rulebook.centralbank.ae/en/rulebook/design-1",
 "mms": "https://rulebook.centralbank.ae/en/rulebook/44-model-inventory-and-grouping",
 "aml": "https://rulebook.centralbank.ae/en/rulebook/federal-decree-law-no-10-2025-regarding-anti-money-laundering-and-combating-financing",
 "bo": "https://rulebook.centralbank.ae/en/rulebook/article-1-40",
 "cblaw": "https://rulebook.centralbank.ae/en/rulebook/federal-decree-law-no-6-2025-regarding-central-bank-regulation-financial-institutions-and",
 "sama": "https://rulebook.sama.gov.sa/en/cyber-security-framework-2",
 "tdracp": "https://tdra.gov.ae/-/media/About/regulations-and-ruling/EN/CONSUMER-PROTECTION-REGULATIONS-VERSION-20-ISSUED-2572023.ashx",
 "tdrareg": "https://tdra.gov.ae/en/tdra-initiatives/registration-for-mobile-consumers",
 "cst": "https://www.cst.gov.sa/en/regulations-and-licenses/regulations/Document-413",
 "gcaa": "https://www.gcaa.gov.ae/en/epublication/Pages/gcaa-cyber-security.aspx",
 "gcaacar": "https://www.gcaa.gov.ae/en/epublication/EPublications/Civil%20Aviation%20Regulations%20(CARs)/CAR%20VII%20-%20AVIATION%20SECURITY%20REGULATIONS/CAR%20Part%20VII-Ed4-Rev1-Oct22-F.pdf",
 "naic": "https://www.gcaa.gov.ae/en/Pages/focus.aspx",
 "dubailaw": "https://dlp.dubai.gov.ae/Legislation%20Reference/2015/Law%20No.%20(26)%20of%202015.html",
 "dubaires": "https://dlp.dubai.gov.ae/Legislation%20Reference/2017/Resolution%20No.%20(2)%20of%202017.html",
 "ecc": "https://cdn.nca.gov.sa/api/files/public/upload/86e09090-44e4-481f-bc28-355673607654_ECC--2024-EN.pdf",
 "doe": "https://doe.gov.ae/Legislation-and-Compliance/Laws-and-Regulations",
 "health": "https://elaws.moj.gov.ae/UAE-MOJ_LC-En/00_Health/UAE-LC-En_2019-02-06_00002_Kait.html?val=EL1",
 "healthret": "https://www.mohap.gov.ae/FlipBooks/PublicHealthPolicies/PHP-LAW-EN-77/files/basic-html/page7.html",
 "adhics": "https://www.doh.gov.ae/-/media/78A323607B4C4ACAA58D0C9ACCFB3D59.ashx",
 "dohai": "https://www.doh.gov.ae/-/media/B84FF5DD027846699C51F36C439A580F.ashx",
 "healthai": "https://mediaoffice.ae/en/news/2026/may/18-05/mohammed-bin-rashid-chairs-uae-cabinet-meeting",
}

def reg(sc, t, x, u, n):
    return dict(sc=sc, t=t, x=x, u=U[u], n=n)

SECURE = ["b_vault", "b_sc", "in_remote", "p_ocp"]
PDPL = reg("UAE", "Personal Data Protection Law (Federal Decree-Law No. 45 of 2021)",
           "Does not apply to government data, to government entities that process personal data, or to health and banking personal data covered by their own legislation.",
           "pdpl", ["di_dpr", "di_cat"])
CIIP = lambda extra: reg("UAE", "Critical Information Infrastructure Protection Policy (Cyber Security Council, September 2025)",
           "Mandatory for government and critical information infrastructure entities. " + extra, "ciip", SECURE)
IA = reg("UAE", "UAE Information Assurance Standard (Cyber Security Council)",
         "Security controls for government and non-government entities responsible for critical information systems. Some controls are always mandatory; others depend on the entity's risk assessment.",
         "ia", ["b_vault", "b_sc", "in_remote"])
AIDA = reg("UAE", "Artificial Intelligence and Data Authority (June 2026)",
           "Approved on 14 June 2026 as the single national body for data, AI and digital government, combining the AI Office, TDRA's Digital Government Sector and the UAE Data Office.",
           "aida", ["p_gov", "p_orch", "p_dint"])
ECC = reg("KSA", "NCA Essential Cybersecurity Controls (ECC-2:2024)",
          "Apply to Saudi government entities and their companies, and to private entities that own, operate or host critical national infrastructure.",
          "ecc", SECURE)

REGS = {
 "aviation": [
  reg("UAE", "GCAA National Civil Aviation Cybersecurity Guidelines", "The GCAA's guidance for managing cyber risk in civil aviation, aligned with the UAE Civil Aviation Cybersecurity Policy.", "gcaa", ["b_vault", "b_sc", "p_ocp"]),
  reg("UAE", "National Advance Information Center (NAIC)", "Carriers must register with the NAIC and submit passenger, crew and cargo data under Federal Decree-Law No. 1 of 2013; no landing permit is issued without a NAIC certificate. Keep that flow separate from commercial passenger data.", "naic", ["src_crm", "di_dpr", "mdm_ent"]),
  PDPL,
  AIDA,
 ],
 "airport": [
  reg("UAE", "GCAA National Civil Aviation Cybersecurity Guidelines", "The GCAA's guidance for managing cyber risk in civil aviation, aligned with the UAE Civil Aviation Cybersecurity Policy.", "gcaa", ["b_vault", "b_sc", "p_ocp"]),
  reg("UAE", "GCAA CAR Part VII, Aviation Security Regulations, 4.9", "Airport operators must identify their critical ICT systems and data used for civil aviation and apply risk-based protective measures.", "gcaacar", ["p_wxd", "p_int", "p_cf", "b_vault"]),
  reg("UAE", "National Advance Information Center (NAIC)", "Carriers must register with the NAIC and submit passenger, crew and cargo data under Federal Decree-Law No. 1 of 2013; no landing permit is issued without a NAIC certificate. Keep that flow separate from operational analytics.", "naic", ["src_crm", "di_dpr"]),
  PDPL,
 ],
 "transportation": [
  PDPL,
  IA,
  AIDA,
  ECC,
 ],
}

# Tour and role lines that cite regulations, rewritten to match the official sources above
TEXT_FIX = [
 ("The matching engine resolves spelling variants and duplicate IDs into one entity, and stewards review uncertain pairs. The 2025 AML law's beneficial-owner rules need entities that link people to the firms they control.",
  "The matching engine resolves spelling variants and duplicate IDs into one entity, and stewards review uncertain pairs. The 2025 AML executive regulations trace beneficial owners through chains of ownership or control, so entities must link people to the firms they control."),
 ("Content guardrails block non-compliant wording, a credit officer signs off, and the bank can suspend the model quickly if it misbehaves.",
  "Content guardrails block non-compliant wording, a credit officer approves or rejects the recommendation, and the bank can promptly suspend the model if it malfunctions, as CBUAE guidance expects."),
 ("TDRA's Consumer Protection Regulations require reasonable measures to protect subscriber information. Data protection rules mask identifiers outside care and fraud teams.",
  "TDRA's Consumer Protection Regulations count call records and usage details as subscriber information with its own privacy article. Data protection rules mask identifiers outside care and fraud teams."),
 ("Government entities typically require sensitive data to stay in the UAE. Running the stack self-managed on OpenShift, with connections using Vault secrets, keeps it there.",
  "Running the stack self-managed on OpenShift in the entity's own environment, with connections using Vault secrets, keeps case data inside the entity's boundary."),
 ("It calls a model served on OpenShift AI inside the UAE. Sending health data to a model hosted abroad needs an approved exception under Federal Law No. 2 of 2019.",
  "It calls a model served on OpenShift AI inside the UAE. Under Federal Law No. 2 of 2019, health data can leave the country only in cases set by a decision of the health authority."),
 ("A model hosted outside the UAE cannot receive health data unless the transfer has been approved under Federal Law No. 2 of 2019.",
  "A model hosted outside the UAE can receive health data only in cases set by a decision of the health authority under Federal Law No. 2 of 2019."),
 ("Holds the model inventory, purpose and risk rating that CBUAE's 2026 AI guidance expects.",
  "Holds the AI inventory with each model's name, purpose and risk rating, which CBUAE's 2026 guidance note asks for."),
 ("The model sits in the watsonx.governance inventory with evaluations in its factsheet, which gives the hospital evidence to show against the DoH standard.",
  "The model sits in the watsonx.governance inventory with evaluations in its factsheet, which gives the hospital evidence to show against the DoH Responsible AI Standard."),
 ("Case files and archives live in IBM Content Cortex under retention and access rules.",
  "Case files and archives live in IBM Content Cortex under retention and access rules."),
 ("Contracts live in IBM Content Cortex, generally available since 26 June 2026, under its records, retention and access rules.",
  "Contracts live in IBM Content Cortex, generally available since 26 June 2026, under its records, retention and access rules."),
]

TEXT_FIX.append(("Keep it in the country", "Keep it inside the boundary"))
TEXT_FIX = [(a, b) for a, b in TEXT_FIX if a != b]
