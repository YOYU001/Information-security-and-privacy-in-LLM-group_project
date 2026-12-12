# Contract risk review: Data License Agreement.pdf

Model: `gpt` · context: full text · cost: NT$1.98

**Total risk score: 22 / 30**

The template limits use and disclosure of the Training Data and requires its deletion, but mandatory public release and unrestricted use of the Trained Model leave substantial risks of data recovery, copying, and competing products. Before signing, the Provider should resolve whether open release is compatible with its commercial goals and require pre-release privacy testing, third-party approval, access logs, audit rights, and verified deletion.

## Part 1: security screen

- Explicit secrets / PII masked before the review: **0**
- Inferred confidential information flagged: **0**

## Part 2: risk register

| # | Risk | Level | Evidence (verified?) | Recommendation |
|---|---|---|---|---|
| 1 | AI Retains Learned Data | 🔴 high | ✅ "Data User will delete all Training Data from its systems and records on termination of this Agreement (or based on the retention period set forth in Attachment " | Add a clause requiring pre-release memorization testing and, at termination, certification that retained models and checkpoints do not reproduce protected Training Data, with deletion or validated remediation where they do. |
| 2 | Third-Party LLM Passthrough | 🟡 potential | ✅ "Data User may not disclose the Training Data to any third party, except to its employees, contractors and consultants (“Representatives”) and then only on a nee" | Require prior written approval for each external AI service, disclosure of its subprocessors and retention practices, and binding prohibitions on secondary use and training. |
| 3 | Model Inversion | 🔴 high | ✅ "Data User agrees to make Trained Model publicly available under an Open Source License that includes a general disclaimer of liability in favor of the Data Prov" | Make public release conditional on documented privacy testing against agreed disclosure thresholds, with remediation and retesting required before release if a threshold is exceeded. |
| 4 | Model Extraction | 🔴 high | ✅ "Insert URL where Data User will make the Trained Model publicly available for download, and include any other relevant instructions for accessing the model." | If preventing competitor copying is required, replace mandatory public download and open-source licensing with controlled access that does not distribute model weights. |
| 5 | Prompt Injection | 🟡 potential | not mentioned | Require provenance checks and screening for malicious training inputs, plus pre-release testing for unintended disclosure triggered by adversarial inputs where applicable. |
| 6 | Repackaging as Partner's Product | 🔴 high | ✅ "This Agreement does not impose any restrictions with respect to the use of the Trained Model." | Prohibit resale, relabeling, or redistribution of Training Data and outputs that reproduce it, and revise the release terms if the Provider also wants to restrict commercialization of other outputs. |
| 7 | IP Ownership Enforceability | 🔴 high | ✅ "Data Provider has no rights or interest in any AI Models or other output developed using the Trained Model because of this Agreement. No implied rights are gran" | Revise Section 4 to reserve the Provider’s rights in Training Data and expressly allocate rights in AI-generated insights without granting the User ownership of material that reproduces protected Training Data. |
| 8 | Unauthorized Purpose Use | 🟡 potential | ✅ "The following Sections of this Agreement will survive termination of this Agreement: Sections 1, 3b (for the duration of the retention period, if any), 3c (for " | Make Section 3(a) survive for as long as any Training Data is retained and specify that post-termination retention does not authorize further training or other use. |
| 9 | Unauthorized Internal Spread | 🟡 potential | ✅ "Data User may not disclose the Training Data to any third party, except to its employees, contractors and consultants (“Representatives”) and then only on a nee" | Require documented approval for role-based access, periodic review of access privileges, and prompt revocation when a Representative no longer needs access. |
| 10 | Data Hoarding / Over-Retention | 🟡 potential | ✅ "Data User may retain the Training Data for the duration of this Agreement. Data User will delete all Training Data from its systems and records on termination o" | Set a firm deletion deadline covering working copies, caches, and backups, require written certification, and isolate any copies retained by law from operational use. |
| 11 | Derivative Product Creation | 🔴 high | ✅ "This Agreement does not impose any restrictions with respect to the use of the Trained Model." | If preventing competing derivative products is required, revise Sections 3(c) and 4(c) together to replace mandatory open-source release with a license that expressly limits competing uses. |
| 12 | Accountability Gap | 🔴 high | not mentioned | Require tamper-resistant logs identifying who accessed, copied, or exported Training Data and when, with a defined retention period and Provider access. |
| 13 | Threshold / Volume Abuse | 🟡 potential | ✅ "Data Provider agrees to make the Training Data (and any updates if applicable) available to the Data User as described in Attachment A." | Specify in Attachment A the minimum data fields, record volumes, and update frequency needed for training, and require approval before any transfer beyond those limits. |
| 14 | Silent Contract Breach | 🔴 high | ✅ "If desired and agreed by the parties, an audit provision could be added to the Agreement to allow Data Provider to confirm compliance with these requirements." | Add an enforceable Provider audit right, including access to relevant records, prompt notice of suspected material noncompliance, and a deadline for corrective action. |
| 15 | Competitor Comparison | 🟢 low | not mentioned |  |

Quotes that could not be found in the contract: 0. This report is decision support only; a human reviewer makes the final call.