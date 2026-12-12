# Contract risk review: Data License Agreement.pdf

Model: `gpt` · context: full text · cost: NT$1.95

Setup: regex + LLM screen · masking + spotlighting · 15-point register + few-shot examples

**Total risk score: 20 / 30**

The template limits use of the Training Data to training the specified model and restricts access on a need-to-know basis, but its public-release requirement creates exposure to model copying, recovery of Training Data, and competing downstream products. The Data Provider should decide which risks are compatible with open release, then add pre-release privacy testing, verifiable deletion, access logging, and enforceable audit rights.

## Part 1: security screen

- Explicit secrets / PII masked before the review: **0**
- Inferred confidential information flagged: **0**

## Part 2: risk register

| # | Risk | Level | Evidence (verified?) | Recommendation |
|---|---|---|---|---|
| 1 | AI Retains Learned Data | 🔴 high | ✅ "This Agreement does not impose any restrictions with respect to the use of the Trained Model." | Require verification before public release that the Trained Model does not retain recoverable Training Data, and require remediation or retirement of affected models and checkpoints under the Data User’s control if recoverable data is later found. |
| 2 | Third-Party LLM Passthrough | 🟡 potential | ✅ "except to its employees, contractors and consultants (“Representatives”) and then only on a need-to-know basis under nondisclosure obligations at least as prote" | Require prior written approval for any external AI platform that would receive Training Data, and require approved platforms to prohibit secondary training and comply with agreed retention and deletion limits. |
| 3 | Model Inversion | 🔴 high | ✅ "Data User agrees to make Trained Model publicly available under an Open Source License that includes a general disclaimer of liability in favor of the Data Prov" | Make public release conditional on documented privacy testing for recovery of Training Data from model outputs and remediation of any findings above agreed thresholds. |
| 4 | Model Extraction | 🔴 high | ✅ "Insert URL where Data User will make the Trained Model publicly available for download, and include any other relevant instructions for accessing the model." | If preventing third-party copying is required, replace the public-download and open-source obligations with controlled access that does not distribute model weights. |
| 5 | Prompt Injection | 🟡 potential | not mentioned | Require validation of training and evaluation inputs and pre-release testing for malicious instructions that could cause the model to disclose or misuse Training Data. |
| 6 | Repackaging as Partner's Product | 🔴 high | ✅ "This Agreement does not impose any restrictions with respect to the use of the Trained Model." | Expressly prohibit resale or rebranding of the Training Data and outputs that substantially reproduce it, and make public release contingent on verifying that the model does not produce such outputs. |
| 7 | IP Ownership Enforceability | 🟡 potential | ✅ "Data Provider has no rights or interest in any AI Models or other output developed using the Trained Model because of this Agreement." | Clarify ownership and license rights for data-derived insights and outputs, including that the Data User acquires no ownership of the underlying Training Data or portions reproduced in those outputs. |
| 8 | Unauthorized Purpose Use | 🟢 low | ✅ "Data User agrees to use the Training Data solely for the purpose of Training the AI Model." |  |
| 9 | Unauthorized Internal Spread | 🟢 low | ✅ "only on a need-to-know basis under nondisclosure obligations at least as protective as this Agreement." |  |
| 10 | Data Hoarding / Over-Retention | 🟡 potential | ✅ "Data User will delete all Training Data from its systems and records on termination of this Agreement (or based on the retention period set forth in Attachment " | Set a deletion deadline covering copies held by the Data User and its Representatives, specify how backups and legally retained copies are handled, and require written certification. |
| 11 | Derivative Product Creation | 🔴 high | ✅ "Data Provider has no rights or interest in any AI Models or other output developed using the Trained Model because of this Agreement." | If competing downstream products must be restricted, revise Sections 3(c) and 4 to replace unrestricted open-source release with a controlled license that expressly limits the specified competing uses. |
| 12 | Accountability Gap | 🔴 high | not mentioned | Require tamper-resistant logs identifying who accessed, copied, exported, or deleted Training Data and when, with a defined retention period and Provider access for review. |
| 13 | Threshold / Volume Abuse | 🟡 potential | not mentioned | Set dataset, update, and export volume limits in Attachment A and require prior written approval for bulk transfers beyond those limits. |
| 14 | Silent Contract Breach | 🔴 high | ✅ "If desired and agreed by the parties, an audit provision could be added to the Agreement to allow Data Provider to confirm compliance with these requirements." | Add an enforceable audit right and require prompt notice and corrective action for material violations, including those that do not constitute security incidents. |
| 15 | Competitor Comparison | 🟡 potential | not mentioned | Require prior written approval before the Data User displays Training Data or outputs that reproduce it in public comparisons with a competitor’s product. |

Quotes that could not be found in the contract: 0. This report is decision support only; a human reviewer makes the final call.