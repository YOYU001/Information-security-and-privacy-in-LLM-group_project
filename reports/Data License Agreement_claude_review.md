# Contract risk review: Data License Agreement.pdf

Model: `claude` · context: full text · cost: NT$7.38

**Total risk score: 20 / 30**

The template protects the raw Training Data reasonably well through purpose limitation (3a), deletion on termination (3b), confidentiality (6) and security safeguards (7), but it requires the Trained Model to be released publicly under an open source license with no use restrictions, and it has the Data Provider give up any rights in the model and its outputs. The Data Provider's main exposures are therefore AI-specific (data retained inside the model, model inversion, unrestricted downstream and competitive use) together with the absence of audit, logging and deletion-certification mechanisms to detect breaches.

## Part 1: security screen

- Explicit secrets / PII masked before the review: **0**
- Inferred confidential information flagged: **0**

## Part 2: risk register

| # | Risk | Level | Evidence (verified?) | Recommendation |
|---|---|---|---|---|
| 1 | AI Retains Learned Data | 🔴 high | ✅ "This Agreement does not impose any restrictions with respect to the use of the Trained Model." | Add a clause requiring pre-release memorization testing of the Trained Model and giving the Data Provider a right to require removal or retraining if the Trained Model reproduces Training Data, since deletion under Section 3b covers only the raw Training Data and not what the model has learned. |
| 2 | Third-Party LLM Passthrough | 🟡 potential | ✅ "Data User may not disclose the Training Data to any third party, except to its employees, contractors and consultants (“Representatives”)" | Add an express prohibition on uploading or processing the Training Data through any third-party AI platform or hosted LLM service not approved in writing by the Data Provider. |
| 3 | Model Inversion | 🔴 high | ✅ "Insert URL where Data User will make the Trained Model publicly available for download" | Add a requirement that the Data User apply privacy-preserving training techniques (e.g., differential privacy, as referenced in the Attachment B comment) and complete a model inversion and membership-inference risk assessment before the public release required by Section 3c. |
| 4 | Model Extraction | 🔴 high | ✅ "Data User agrees to make Trained Model publicly available under an Open Source License" | Add a Data Provider right to review the Trained Model before public release, or to elect a restricted (non-open-source) release, since Section 3c makes the Trained Model publicly available to anyone, including competitors. |
| 5 | Prompt Injection | 🟡 potential | not mentioned | Add an obligation for the Data User to validate and sanitize all training inputs and to prevent malicious or poisoned data from being mixed with the Training Data, as this risk is not addressed anywhere in the contract. |
| 6 | Repackaging as Partner's Product | 🟡 potential | ✅ "Data User agrees to make Trained Model publicly available under an Open Source License that includes a general disclaimer of liability in favor of the Data Prov" | Add a clause prohibiting the Data User from commercially reselling or branding the Training Data or Training Data-derived outputs as its own proprietary data product. |
| 7 | IP Ownership Enforceability | 🔴 high | ✅ "If there are any rights Data Provider holds in the Trained Model by virtue of Data User’s Training, Data Provider irrevocably grants Data User a sublicensable l" | Revise Sections 4(a) and 4(b) so the Data Provider keeps ownership of, or at least a license-back to, insights and outputs that directly reproduce or reveal the Training Data, instead of irrevocably granting all such rights and disclaiming all interest. |
| 8 | Unauthorized Purpose Use | 🟢 low | ✅ "Data User agrees to use the Training Data solely for the purpose of Training the AI Model." |  |
| 9 | Unauthorized Internal Spread | 🟡 potential | ✅ "Data User may not disclose the Training Data to any third party, except to its employees, contractors and consultants (“Representatives”) and then only on a nee" | Amend Section 6c to require the Data Provider's prior written approval before Training Data is disclosed to contractors and consultants, and to require a maintained list of authorized Representatives. |
| 10 | Data Hoarding / Over-Retention | 🟡 potential | ✅ "Data User will delete all Training Data from its systems and records on termination of this Agreement (or based on the retention period set forth in Attachment " | Add a requirement that the Data User deliver a written certification of deletion within a fixed period after termination, and that it notify the Data Provider of any data kept under the 'required by applicable law' exception. |
| 11 | Derivative Product Creation | 🔴 high | ✅ "Data Provider has no rights or interest in any AI Models or other output developed using the Trained Model because of this Agreement." | Narrow Section 4(c) to prohibit using the Trained Model or Training Data to build a product that competes with the Data Provider's own offerings. |
| 12 | Accountability Gap | 🔴 high | not mentioned | Add an obligation for the Data User to keep access logs recording who accessed the Training Data and when, and to provide those logs to the Data Provider on request. |
| 13 | Threshold / Volume Abuse | 🟢 low | ✅ "Data Provider agrees to make the Training Data (and any updates if applicable) available to the Data User as described in Attachment A." |  |
| 14 | Silent Contract Breach | 🔴 high | ✅ "If desired and agreed by the parties, an audit provision could be added to the Agreement to allow Data Provider to confirm compliance with these requirements." | Add a binding audit clause, as the Section 7 comment itself suggests, giving the Data Provider the right to inspect the Data User's compliance with Sections 3, 6 and 7, plus periodic compliance attestations. |
| 15 | Competitor Comparison | 🟡 potential | not mentioned | Add a clause prohibiting the Data User from publicly displaying, benchmarking or comparing the Training Data, or outputs derived from it, against any competitor's product without the Data Provider's prior written consent. |

Quotes that could not be found in the contract: 0. This report is decision support only; a human reviewer makes the final call.