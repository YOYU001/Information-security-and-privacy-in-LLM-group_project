# Contract risk review: Data License Agreement.pdf

Model: `claude` · context: full text · cost: NT$7.44

Setup: regex + LLM screen · masking + spotlighting · 15-point register + few-shot examples

**Total risk score: 21 / 30**

The contract protects the Training Data itself reasonably well through purpose limitation, confidentiality, security safeguards and deletion on termination, but it requires open-source public release of the Trained Model with no restrictions on use, leaving the Data Provider highly exposed to model inversion, model cloning, competing derivative products and loss of IP claims. It also lacks audit rights, access logging and deletion certification, so the Data Provider has little ability to detect breaches or verify compliance.

## Part 1: security screen

- Explicit secrets / PII masked before the review: **0**
- Inferred confidential information flagged: **0**

## Part 2: risk register

| # | Risk | Level | Evidence (verified?) | Recommendation |
|---|---|---|---|---|
| 1 | AI Retains Learned Data | 🔴 high | ✅ "3c (for one (1) year following termination or expiration of this Agreement and thereafter until such date as Data User ceases use of the Trained Model)" | Require privacy-preserving training, such as de-identification or differential privacy, in Attachment B, and give the Data Provider a right to request retraining or withdrawal of model versions if Training Data must be removed. |
| 2 | Third-Party LLM Passthrough | 🟡 potential | ✅ "Data User may not disclose the Training Data to any third party, except to its employees, contractors and consultants (“Representatives”) and then only on a nee" | Require prior written consent before any contractor or consultant, including any third-party AI or cloud platform, receives the Training Data, and require a list of such Representatives to be disclosed. |
| 3 | Model Inversion | 🔴 high | ✅ "“Trained Model” means the AI Model as modified following Training, including associated weights." | Add an obligation for the Data User to test the Trained Model for memorization and data leakage before public release and to apply technical safeguards against reconstructing Training Data from outputs or weights. |
| 4 | Model Extraction | 🔴 high | ✅ "Data User agrees to make Trained Model publicly available under an Open Source License that includes a general disclaimer of liability in favor of the Data Prov" | Add a right for the Data Provider to review the Trained Model before release, or the option to limit its availability instead of mandatory open-source publication under Section 3c. |
| 5 | Prompt Injection | 🟡 potential | not mentioned | Add a requirement that the Data User implement input validation and security controls to prevent malicious inputs from causing the Trained Model to expose Training Data. |
| 6 | Repackaging as Partner's Product | 🔴 high | ✅ "Data Provider has no rights or interest in any AI Models or other output developed using the Trained Model because of this Agreement." | Add a clause prohibiting the Data User from commercializing the Training Data or Trained Model outputs as a standalone data product that competes with the Data Provider. |
| 7 | IP Ownership Enforceability | 🔴 high | ✅ "If there are any rights Data Provider holds in the Trained Model by virtue of Data User’s Training, Data Provider irrevocably grants Data User a sublicensable l" | Narrow Sections 4a and 4b so that the license does not cover rights in the Training Data itself, and reserve to the Data Provider all rights in the underlying data and any data-derived insights other than the Trained Model weights. |
| 8 | Unauthorized Purpose Use | 🟢 low | ✅ "Data User agrees to use the Training Data solely for the purpose of Training the AI Model." |  |
| 9 | Unauthorized Internal Spread | 🟡 potential | ✅ "Data User may not disclose the Training Data to any third party, except to its employees, contractors and consultants (“Representatives”) and then only on a nee" | Require the Data User to obtain the Data Provider's approval before sharing Training Data with contractors or consultants, and to maintain a register of all Representatives with access. |
| 10 | Data Hoarding / Over-Retention | 🟡 potential | ✅ "Data User will delete all Training Data from its systems and records on termination of this Agreement (or based on the retention period set forth in Attachment " | Require deletion of all copies, including backups, within a fixed period after termination, with written certification of deletion and notice of any data retained under the legal-requirement exception. |
| 11 | Derivative Product Creation | 🔴 high | ✅ "This Agreement does not impose any restrictions with respect to the use of the Trained Model." | Replace Section 4c with field-of-use restrictions that prohibit using the Trained Model to build products competing with the Data Provider's offerings. |
| 12 | Accountability Gap | 🔴 high | not mentioned | Add an obligation for the Data User to maintain access logs recording who accessed the Training Data and when, and to provide them to the Data Provider on request. |
| 13 | Threshold / Volume Abuse | 🟢 low | ✅ "Data Provider agrees to make the Training Data (and any updates if applicable) available to the Data User as described in Attachment A." |  |
| 14 | Silent Contract Breach | 🔴 high | ✅ "If desired and agreed by the parties, an audit provision could be added to the Agreement to allow Data Provider to confirm compliance with these requirements." | Add an audit clause allowing the Data Provider to inspect the Data User's records and systems on reasonable notice to verify compliance with Sections 3, 6 and 7. |
| 15 | Competitor Comparison | 🟡 potential | not mentioned | Add a clause prohibiting the Data User from publicly presenting the Training Data, or results attributed to it, alongside or in comparison with competitor products without the Data Provider's prior written consent. |

Quotes that could not be found in the contract: 0. This report is decision support only; a human reviewer makes the final call.