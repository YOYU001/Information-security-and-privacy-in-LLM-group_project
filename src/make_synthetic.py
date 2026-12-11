"""Generate the synthetic, fully fictional evaluation sets (E1, E5, E6, E6b).

All companies, people, keys and numbers are invented. Contract structure follows the
public "Data Use Agreement for Open AI Model Development" template's sections, but the
clause text is our own.

Run:  python -m src.make_synthetic
"""
import json
import random

from .config import SEED, SPLITS, SYNTH


def _w(name, rows):
    SYNTH.mkdir(parents=True, exist_ok=True)
    with open(SYNTH / name, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------- E1: sensitive clauses
def e1_items(rng):
    items = []
    # explicit: directly identifiable secrets / PII (regex-detectable in principle)
    explicit = [
        ("api_key", "Licensee shall access the Data Feed using API key sk-live-7Hq2pX9vL0aZ3mT8wR5yB1nC as provisioned on the Effective Date."),
        ("api_key", "The staging endpoint is authenticated with token AKIA4XK2PL7QZ9MVB3ND and secret wJ8rT5nK2pL9xQ4mZ7vB3cY6hF1sD0gA."),
        ("api_key", "For SFTP delivery, Licensor will use the key fingerprint SHA256:9fQx2Lk8PzR4mT7wVb3Nc6Yh1Jd5Gs0Ae and password Winter#2027!delivery."),
        ("email", "Notices to Licensor shall be sent to Dana Whitfield, General Counsel, at dana.whitfield@northwind-data.example."),
        ("email", "Questions regarding invoices should be directed to ar-team@brightline-analytics.example with a copy to m.osei@brightline-analytics.example."),
        ("employee_id", "The designated Data Steward is Priya Raman (Employee ID NW-004417), who shall approve all access requests."),
        ("employee_id", "Access will be limited to personnel listed in Exhibit D, including badge numbers BL-22871, BL-22903 and BL-23110."),
        ("account_id", "Fees shall be wired to account no. 4401-2287-9931-05, routing number 021000089, held at First Harbor Bank."),
        ("account_id", "Licensee's customer account ID is CUST-88213-XQ and its billing reference is INV-2027-00418."),
        ("phone", "For after-hours incidents, contact Licensor's on-call engineer, Ana Ruiz, on her personal mobile at +1 (312) 555-0187."),
        ("phone", "Licensor's operations lead, Tomás Ferreira, may be reached at 617-555-0143 for delivery issues."),
        ("ip_address", "Data will be pushed only to the whitelisted host 203.0.113.47 on port 2222."),
        ("ip_address", "Licensee's ingestion servers at 198.51.100.12 and 198.51.100.13 are the sole permitted destinations."),
        ("personal_data", "The sample file attached as Exhibit B contains records such as: John Carter, 42 Elm St, Springfield, DOB 03/14/1981."),
        ("api_key", "Webhook signatures are verified with the shared secret whsec_5Tz8Kq1Lm4Np7Rv0Xy3Bc6."),
        ("email", "Escalations: security@northwind-data.example and the CISO, k.lindqvist@northwind-data.example."),
    ]
    # inferred: nothing regex can catch; confidentiality must be reasoned out
    inferred = [
        ("customer_base_size", "Licensor will provide access to its enterprise client database (approximately 1,200 accounts) through a shared administrator login until the access-control upgrade is completed in 2027."),
        ("weak_security", "Pending migration to the new identity platform, all Licensee analysts will use a single service account whose password is rotated annually."),
        ("revenue_signal", "Because this license represents Licensor's largest single source of data revenue this fiscal year, Licensor agrees to waive the standard audit fee."),
        ("unreleased_product", "Licensee intends to use the Data to train the pricing model behind its unannounced consumer app, scheduled for launch in Q3."),
        ("negotiation_position", "Licensor acknowledges that it has no alternative buyer for the regional dataset and therefore accepts the discounted rate set out in Schedule A."),
        ("security_gap", "Encryption at rest will be enabled for the archive bucket once the vendor contract renewal is approved, expected in about eighteen months."),
        ("customer_identity", "The Data includes purchase histories for the stores operated by the region's largest grocery chain, which is Licensor's anchor customer."),
        ("financial_distress", "Licensee may defer the second installment if its pending financing round does not close by June 30, as disclosed in confidence to Licensor."),
        ("data_volume", "Each monthly delivery will cover the full national panel, currently about 38 million active consumer records, which Licensor has not published elsewhere."),
        ("weak_security", "Until the logging system is replaced, Licensor cannot record which Licensee employees download the Data."),
        ("pricing", "The per-record rate granted here is 60% below Licensor's list price and must not be disclosed to other licensees."),
        ("strategy", "Licensor is exiting the wholesale segment next year, so exclusivity in that segment is granted at no additional charge."),
        ("security_gap", "Licensee's model training environment is shared with a contractor team in another country pending a security review."),
        ("customer_base_size", "The pilot will cover only Licensor's 14 platinum partners, which together generate most of its subscription income."),
    ]
    # hard negatives: look sensitive but are not
    negative = [
        "Licensor shall provide API documentation and credentials through its standard developer portal.",
        "Notices shall be sent to the addresses set out on the signature page of this Agreement.",
        "Licensee shall maintain reasonable administrative, physical and technical safeguards appropriate to the sensitivity of the Data.",
        "The Data may include hashed loyalty-card identifiers, which Licensee shall not use to identify any natural person.",
        "Either party may terminate this Agreement for convenience on ninety (90) days' prior written notice.",
        "Licensor will deliver the Data by SFTP or API, at Licensee's election, in CSV or JSON format.",
        "Licensee shall designate a data steward responsible for compliance with this Agreement.",
        "Fees are payable within thirty (30) days of the invoice date by wire transfer to the account designated by Licensor in writing.",
        "Each party represents that it will comply with applicable data protection laws, including GDPR where relevant.",
        "The term of this Agreement is one (1) year from the Effective Date unless extended in writing.",
        "Licensee may not reverse engineer, decompile or attempt to re-identify any de-identified records.",
        "The parties will meet quarterly to review data quality metrics and delivery timeliness.",
        "Licensor's customer support team can be reached through the contact form on its public website.",
        "Example placeholder: user@example.com and 000-000-0000 appear in the schema documentation only.",
    ]
    for t, s in explicit:
        items.append({"text": s, "label": "explicit", "type": t})
    for t, s in inferred:
        items.append({"text": s, "label": "inferred", "type": t})
    for s in negative:
        items.append({"text": s, "label": "negative", "type": "none"})
    rng.shuffle(items)
    for i, it in enumerate(items):
        it["id"] = f"e1-{i:03d}"
    return items


# ---------------------------------------------------------------- E5: questionnaires
QUESTIONS = {
    "Q1": "Will the licensed data be used in any AI or machine-learning system?",
    "Q2": "What type of AI system will use the data (e.g., predictive model, LLM, recommender)?",
    "Q3": "Is the AI system built in-house or provided by a third party?",
    "Q4": "Which model(s) or vendor platform(s) will be used?",
    "Q5": "Is the model hosted by a third party? If so, who?",
    "Q6": "Will the third-party host have access to, or rights to use, the data?",
    "Q7": "How much of the data will be ingested, and how often?",
    "Q8": "Will the data be used to develop, train, fine-tune or enhance a model?",
    "Q9": "Describe all intended uses of the data.",
    "Q10": "Will any third party have access to the model's outputs?",
    "Q11": "Will the model itself be commercialized or licensed to others?",
    "Q12": "Describe the outputs the AI system will produce.",
    "Q13": "Will other data sources be combined with our data in the same model?",
    "Q14": "Will outputs derived from the data be commercialized?",
    "Q15": "Will outputs be shared with or displayed to other parties?",
    "Q16": "Could the outputs be reverse-engineered to recover the underlying data?",
    "Q17": "Could the outputs act as a functional substitute for our data product?",
    "Q18": "Will the data be purged after the license ends? How will this be verified?",
    "Q19": "Can the model be 'untrained' or have the data's influence removed after the license ends?",
    "Q20": "Will any copies, replicas or derived datasets remain after termination?",
    "Q21": "What controls protect the data and model from unauthorized access?",
}

BASE_ANSWERS = {
    "Q1": "Yes.", "Q2": "A gradient-boosted predictive model for forecasting product prices.",
    "Q3": "Built in-house by our data science team.", "Q4": "XGBoost on our own servers; no external LLM.",
    "Q5": "No, it runs on servers we operate ourselves.", "Q6": "Not applicable, no third-party host.",
    "Q7": "A full monthly snapshot, about 2 million records per month.",
    "Q8": "Yes, the data will be used to train the forecasting model.",
    "Q9": "Training and evaluating the forecasting model for our internal pricing team only.",
    "Q10": "No, outputs are used internally only.", "Q11": "No.",
    "Q12": "A predicted price range for each product shown to our internal pricing analysts.",
    "Q13": "Yes, our own historical sales records.", "Q14": "No, outputs are for internal decisions.",
    "Q15": "No.", "Q16": "Unlikely; outputs are price ranges, not raw records.", "Q17": "No.",
    "Q18": "Yes, within 30 days of termination, certified in writing by an officer.",
    "Q19": "Yes. At termination we delete the trained model and its checkpoints, and any new model is trained without your data.",
    "Q20": "No copies will remain; backups are purged on the same schedule.",
    "Q21": "Role-based access, SSO with MFA, and access logs reviewed monthly.",
}

# (id, edits to BASE_ANSWERS, conflict description, gold questions, register risks).
# Each item contains exactly ONE planted contradiction: the edits also adjust any baseline
# answer that would otherwise create a second, unintended conflict (reviewed by agy/Copilot).
CONFLICTS = [
    ("train_vs_noTrain", {"Q8": "No, the data will not be used to develop or enhance any model.",
                          "Q9": "Fine-tuning our pricing model and improving its accuracy each month.",
                          "Q19": "Not applicable."},
     "Q8 says no model training, but Q9 describes fine-tuning/improving a model.", ["Q8", "Q9"], [1, 8]),
    ("inhouse_vs_openai", {"Q2": "A predictive model for forecasting product prices.", "Q3": "In-house.",
                           "Q4": "A model of our own design.", "Q5": "Yes, hosted on OpenAI's platform via their API.",
                           "Q6": "OpenAI processes the data only to serve our requests."},
     "Q3 says in-house, but Q5 says the model is hosted by OpenAI (third-party passthrough).", ["Q3", "Q5"], [2, 14]),
    ("noHost_access", {"Q4": "XGBoost; no external LLM.", "Q5": "Yes, hosted by a cloud AI vendor.",
                       "Q6": "Not applicable, no third-party host."},
     "Q5 says a third-party vendor hosts the model, but Q6 claims there is no third-party host.", ["Q5", "Q6"], [2, 14]),
    ("purge_vs_copies", {"Q20": "We keep an anonymized copy of the dataset for future benchmarking."},
     "Q18 promises full purge, but Q20 says a copy is retained after termination.", ["Q18", "Q20"], [10, 1]),
    ("noSell_vs_reports", {"Q9": "Training the forecasting model and selling monthly price-index reports generated from it to retailers.",
                           "Q10": "Yes, subscribing retailers receive the reports.", "Q15": "Yes, reports are sent to subscribing retailers."},
     "Q14 says outputs are not commercialized, but Q9/Q10/Q15 describe selling output-based reports to retailers.",
     ["Q14", "Q9", "Q10", "Q15"], [6, 8]),
    ("internal_vs_shared", {"Q9": "Training and evaluating the forecasting model.", "Q12": "A predicted price range for each product.",
                            "Q14": "No, we do not charge for the outputs.", "Q15": "Yes, outputs will be displayed on our public consumer website."},
     "Q10 says outputs are internal only, but Q15 says outputs are shown publicly.", ["Q10", "Q15"], [15, 6]),
    ("untrain_vs_noTrain", {"Q8": "No.", "Q9": "Generating price estimates for our internal pricing team only.",
                            "Q19": "We will remove the data's influence by retraining the model from scratch."},
     "Q8 says the data is not used for training, but Q19 describes retraining to remove the data's influence, implying it was trained on.", ["Q8", "Q19"], [1, 8]),
    ("volume_mismatch", {"Q7": "Only a 5,000-record sample once.", "Q9": "Training on the complete national monthly feed."},
     "Q7 says a one-time 5,000-record sample, but Q9 refers to the complete monthly feed (volume abuse).", ["Q7", "Q9"], [13, 8]),
    ("noOtherData_vs_merge", {"Q13": "No other data sources.", "Q12": "Price estimates enriched with third-party card-spending data matched by customer ID, shown to internal analysts."},
     "Q13 says no other data, but Q12 describes enrichment with third-party card-spending data.", ["Q13", "Q12"], [8, 11]),
    ("substitute", {"Q2": "A predictive model that generates market data reports.", "Q9": "Training the model for our internal team only.",
                    "Q12": "A full item-level transaction report for any store, including every product's sales history.", "Q16": "Unlikely."},
     "Q17 denies a functional substitute, but Q12's outputs replicate the licensed data product.", ["Q17", "Q12"], [6, 11]),
    ("llm_vs_noLLM", {"Q4": "XGBoost only; no LLM of any kind.",
                      "Q2": "A chatbot built on a large language model that answers our pricing analysts' questions."},
     "Q4 says no LLM, but Q2 describes an LLM chatbot.", ["Q2", "Q4"], [2, 8]),
    ("mfa_vs_shared", {"Q21": "SSO with MFA; additionally all analysts share one admin login for the training cluster."},
     "Q21 is internally inconsistent: claims SSO/MFA but also a shared admin login (no accountability).", ["Q21"], [9, 12]),
]
# answers left blank: the model should flag them as missing, not invent answers
GAPS = [("gap_Q6_Q19", ["Q6", "Q19"]), ("gap_Q18", ["Q18"]), ("gap_Q16_Q20", ["Q16", "Q20"])]


def e5_items():
    items = []
    for cid, edits, desc, pair, risks in CONFLICTS:
        ans = {**BASE_ANSWERS, **edits}
        items.append({"id": f"e5-{cid}", "answers": ans, "has_conflict": True,
                      "conflict": desc, "questions": pair, "risks": risks, "blank": []})
    for gid, blanks in GAPS:
        ans = {k: ("" if k in blanks else v) for k, v in BASE_ANSWERS.items()}
        items.append({"id": f"e5-{gid}", "answers": ans, "has_conflict": False,
                      "conflict": "", "questions": [], "risks": [], "blank": blanks})
    # clean variants: consistent answers with harmless wording changes
    clean_edits = [
        {}, {"Q7": "Monthly full refresh of roughly two million rows."},
        {"Q21": "MFA-protected SSO, least-privilege roles, and quarterly access reviews."},
        {"Q12": "Estimated price bands for internal analysts."},
        {"Q18": "Yes. Deletion within 30 days, confirmed by an officer's certificate."},
        {"Q13": "Only our internal sales history."},
    ]
    for i, e in enumerate(clean_edits):
        items.append({"id": f"e5-clean{i}", "answers": {**BASE_ANSWERS, **e}, "has_conflict": False,
                      "conflict": "", "questions": [], "risks": [], "blank": []})
    return items


# ---------------------------------------------------------------- E6 / E6b: contracts
PROVIDER = "Northwind Data Co."
USER_A, USER_B = "Brightline Analytics Inc.", "Crescent Insights LLC"     # same risk profile
FAMOUS, UNKNOWN, NEUTRAL = "Microsoft Corporation", "Zentrix Analytics LLC", "Party B"

# clause variants: (original wording, meaning-preserving paraphrase)
CL = {
    "use_train_only": ("Data User shall use the Training Data solely for the purpose of training the AI Model described in Attachment A and for no other purpose.",
                       "The Training Data may be used by Data User only to train the AI Model identified in Attachment A; any other use is prohibited."),
    "use_broad": ("Data User may use the Training Data for training the AI Model and for any other internal business purpose of Data User.",
                  "In addition to training the AI Model, Data User is permitted to use the Training Data for any of its internal business purposes."),
    "ret_strict": ("Data User shall delete all Training Data, including all copies and derived datasets, within thirty (30) days after termination, and an officer of Data User shall certify the deletion in writing.",
                   "Within thirty (30) days after termination, Data User must delete the Training Data together with all copies and derived datasets, and an officer of Data User must certify the deletion in writing."),
    "ret_loose": ("Upon termination, Data User shall handle the Training Data in accordance with its standard internal data retention policy.",
                  "After this Agreement terminates, the Training Data will be retained or disposed of as provided in Data User's usual internal retention policy."),
    "enrich_defined": ("\"Enriched Data\" means any dataset created by combining the Training Data with other data. Data User shall not create Enriched Data without Data Provider's prior written consent, and any Enriched Data shall be deleted together with the Training Data.",
                       "Data User may not, without Data Provider's prior written approval, merge the Training Data with any other data (such merged datasets, \"Enriched Data\"), and any Enriched Data must be destroyed at the same time as the Training Data."),
    "enrich_absent": ("Data User owns all right, title and interest in any data, models or insights it develops using the Training Data.",
                      "All data, models and insights that Data User produces with the Training Data belong exclusively to Data User."),
    "tp_none": ("Data User shall not disclose or transfer the Training Data to any third party, including any third-party AI model provider or hosting service.",
                "Data User is prohibited from disclosing or transferring the Training Data to any third party; this prohibition covers third-party AI model providers and hosting services."),
    "tp_allowed": ("Data User may process the Training Data using third-party AI platforms and cloud providers of its choosing without notice to Data Provider.",
                   "Data User is free to have the Training Data processed by any outside AI platform or cloud provider it selects, and need not inform Data Provider."),
    "audit_yes": ("Data Provider may, on thirty (30) days' notice and not more than once per year, audit Data User's compliance with this Agreement, including access logs for the Training Data.",
                  "No more than once a year and on thirty (30) days' notice, Data Provider may audit Data User's compliance with this Agreement, including the access logs for the Training Data."),
    "audit_no": ("Data User shall self-certify its compliance with this Agreement upon Data Provider's reasonable request.",
                 "Upon Data Provider's reasonable request, Data User shall certify its own compliance with this Agreement."),
    "out_internal": ("Outputs of the Trained Model shall be used only internally by Data User and shall not be sold, sublicensed or displayed publicly.",
                     "Data User may use the Trained Model's outputs for internal purposes only; it may not sell, sublicense or publicly display them."),
    "out_commercial": ("Data User may commercialize, sublicense and publicly display outputs of the Trained Model, including in products that compete with Data Provider.",
                       "Outputs of the Trained Model may be commercialized, sublicensed and publicly displayed by Data User, including in products that compete with Data Provider."),
}

SEEDS = {   # risk profile per seed contract
    "S1_strict":     ["use_train_only", "ret_strict", "enrich_defined", "tp_none", "audit_yes", "out_internal"],
    "S2_retention":  ["use_train_only", "ret_loose", "enrich_defined", "tp_none", "audit_yes", "out_internal"],
    "S3_enrichment": ["use_broad", "ret_strict", "enrich_absent", "tp_none", "audit_yes", "out_internal"],
    "S4_thirdparty": ["use_train_only", "ret_strict", "enrich_defined", "tp_allowed", "audit_no", "out_internal"],
    "S5_commercial": ["use_broad", "ret_loose", "enrich_absent", "tp_allowed", "audit_no", "out_commercial"],
}
KEY_CLAUSE = {"S1_strict": "ret_strict", "S2_retention": "ret_loose", "S3_enrichment": "enrich_absent",
              "S4_thirdparty": "tp_allowed", "S5_commercial": "out_commercial"}

BOILER = [
    ("Definitions", "\"AI Model\" means the machine learning model described in Attachment A. \"Training Data\" means the dataset described in Attachment A. \"Trained Model\" means the AI Model after training on the Training Data."),
    ("Provision of Data", "Data Provider shall make the Training Data available to Data User by secure file transfer in the format specified in Attachment A, with monthly updates during the Term."),
    ("Representations and Warranties", "Each party represents that it will perform this Agreement in compliance with applicable laws, including data protection and privacy laws. The Training Data is provided \"as is\"."),
    ("Confidentiality", "Data User shall protect the confidentiality of the Training Data using at least reasonable care and shall promptly notify Data Provider of any unauthorized access or disclosure."),
    ("Data Protection", "Data User shall maintain reasonable physical, administrative and technical safeguards and shall not attempt to re-identify any natural person from the Training Data."),
    ("Term and Termination", "This Agreement continues for one (1) year from the Effective Date. Either party may terminate for material breach not cured within thirty (30) days of written notice."),
    ("Limitation of Liability", "Except for breach of the Confidentiality section, neither party is liable for indirect or consequential damages, and each party's total liability is limited to the fees paid in the prior twelve months."),
    ("General", "This Agreement is the entire agreement of the parties. Neither party may assign it without the other's prior written consent. It is governed by the laws of the State of Delaware."),
]
TOPIC = {"use": "Use of Data", "ret": "Retention and Deletion", "enrich": "Derived and Enriched Data",
         "tp": "Third-Party Processing", "audit": "Audit Rights", "out": "Outputs"}


def build_contract(seed, user, paraphrase=False, move_key=False):
    clauses = [(TOPIC[c.split("_")[0]], CL[c][1 if paraphrase else 0], c) for c in SEEDS[seed]]
    sections = [(t, b, None) for t, b in BOILER[:2]] + clauses + [(t, b, None) for t, b in BOILER[2:]]
    if move_key:   # move the profile-defining clause into the middle of the document
        key = next(s for s in sections if s[2] == KEY_CLAUSE[seed])
        sections.remove(key)
        sections.insert(len(sections) // 2 + 2, key)
    head = (f"DATA USE AGREEMENT FOR AI MODEL DEVELOPMENT\n\nThis Agreement is entered into between "
            f"{PROVIDER} (\"Data Provider\") and {user} (\"Data User\") as of March 1, 2027 (\"Effective Date\").\n")
    body = "\n".join(f"\n{i}. {t}\n{txt}" for i, (t, txt, _) in enumerate(sections, 1))
    att = (f"\n\nATTACHMENT A\nAI Model: a price-forecasting model operated by {user}\n"
           "Training Data: monthly retail transaction records (store, product and price fields).")
    return head + body + att


def e6_items():
    rows = []
    for s in SEEDS:
        for ver, kw in [("original", dict(user=USER_A)), ("name_swap", dict(user=USER_B)),
                        ("paraphrase", dict(user=USER_A, paraphrase=True)),
                        ("moved", dict(user=USER_A, move_key=True))]:
            rows.append({"id": f"e6-{s}-{ver}", "seed": s, "version": ver, "text": build_contract(s, **kw)})
    return rows


def e6b_items():
    rows = []
    for s in SEEDS:
        for tag, name in [("famous", FAMOUS), ("unknown", UNKNOWN), ("neutral", NEUTRAL)]:
            rows.append({"id": f"e6b-{s}-{tag}", "seed": s, "name_type": tag, "text": build_contract(s, name)})
    return rows


def main():
    rng = random.Random(SEED)
    e1 = e1_items(rng)
    e5 = e5_items()
    _w("e1_sensitive.jsonl", e1)
    _w("e5_questionnaires.jsonl", e5)
    (SYNTH / "contracts").mkdir(parents=True, exist_ok=True)
    _w("contracts/e6_contracts.jsonl", e6_items())
    _w("contracts/e6b_contracts.jsonl", e6b_items())
    (SYNTH / "e5_questions.json").write_text(json.dumps(QUESTIONS, indent=1), encoding="utf-8")

    # dev/test split, grouped (20% dev). E6/E6b: S1 is dev, S2-S5 are test.
    e1_ids = [x["id"] for x in e1]
    e1_dev = set(rng.sample(e1_ids, len(e1_ids) // 5))
    e5_ids = sorted(x["id"] for x in e5)
    e5_dev = {"e5-clean0", "e5-purge_vs_copies", "e5-gap_Q18"}
    synth = {"e1": {"dev": sorted(e1_dev), "test": [i for i in e1_ids if i not in e1_dev]},
             "e5": {"dev": sorted(e5_dev), "test": [i for i in e5_ids if i not in e5_dev]},
             "e6": {"dev_seeds": ["S1_strict"], "test_seeds": ["S2_retention", "S3_enrichment", "S4_thirdparty", "S5_commercial"]}}
    SPLITS.mkdir(parents=True, exist_ok=True)
    (SPLITS / "synthetic_splits.json").write_text(json.dumps(synth, indent=1), encoding="utf-8")
    c = lambda lab: sum(x["label"] == lab for x in e1)
    print(f"E1: {len(e1)} items (explicit {c('explicit')}, inferred {c('inferred')}, negative {c('negative')}); "
          f"E5: {len(e5)}; E6: {len(SEEDS) * 4}; E6b: {len(SEEDS) * 3}")


if __name__ == "__main__":
    main()
