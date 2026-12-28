# RATF–MDCG Cybersecurity

Research artifacts and supplementary materials for the **Regulatory-to-Assurance Traceability Framework (RATF)** applied to EU medical-device cybersecurity guidance.

## Research overview

**Manuscript:** *Operationalising EU Medical Device Cybersecurity Guidance: A Regulatory-to-Assurance Traceability Framework*

The study examines how to determine whether an apparent omission in cybersecurity guidance warrants regulatory clarification, can be addressed through existing mechanisms, or requires additional implementation evidence. Its primary subject is MDCG 2019-16 (rev. 1), the European Medical Device Coordination Group's guidance on cybersecurity for medical devices.

RATF connects regulatory expectations to responsible actors, supporting evidence, lifecycle changes and reviewable assurance decisions. It assesses four dimensions:

| Dimension | Assessment question |
| --- | --- |
| Role clarity (RC) | Who is responsible, and where do responsibilities and handoffs lie? |
| Evidence specificity (ES) | What evidence is relevant, and what information should it contain? |
| Decision triggers (DT) | When is action or reassessment required? |
| Auditability (AU) | Can a reviewer reconstruct and examine the basis of a decision? |

A guidance-level gap requires affirmative evidence of three conditions: applicability, residual material ambiguity and proportionality of the proposed clarification.

## Documentary assessment

The study evaluates 33 purposively selected documentary questions across seven themes derived from MedSecurance's published recommendations for MDCG 2019-16. Four additional constructed boundary cases examine regulatory scope and justified flexibility; they are excluded from the documentary findings.

| Theme | Documentary questions |
| --- | ---: |
| R1 — Terminology | 4 |
| R2 — Surveillance and support transitions | 7 |
| R3 — Software composition | 5 |
| R4 — Verification and validation | 4 |
| R5 — Operating environments | 4 |
| R6 — Interoperability and regulatory scope | 5 |
| R7 — Vulnerability and incident handling | 4 |
| **Total** | **33** |

### Reported findings

| Disposition | Questions |
| --- | ---: |
| Already covered (AC) | 18 |
| External coverage (EC) | 8 |
| Unresolved (UR) | 7 |
| Confirmed guidance-level gap (GL) | 0 |
| **Total** | **33** |

Six of the seven unresolved questions concern auditability. The purposive selection of questions may influence this concentration. These results do not establish that the guidance is complete, that organisations comply with it, or that medical devices are secure.

## Supplementary materials

The accompanying manuscript describes the following artifacts. Use the filenames present in the repository when locating them.

| Artifact | Contents |
| --- | --- |
| S1 | Documentary corpus, source register and access limitations |
| S2 | Assessment records A01–A37, provision locators, coding and dispositions |
| S3 | Codebook and classification definitions |
| S4 | Competing interpretations and limitations |
| S5 | Assurance traceability records and implications |
| S6 | Provenance of the seven assessment themes |
| S7 | Constructed applications and documentary post-market case |
| S8 | Connections between assessment records and policy responses |
| `summarise.py` | Python script for descriptive distributions and register consistency checks |

## Reproducibility

1. Obtain the version of the supplementary materials corresponding to the manuscript.
2. Inspect S1 and S3 for the documentary boundaries and coding definitions.
3. Review the source locators and assessment rationale in S2.
4. Run the accompanying `summarise.py` script using its documented input paths and any applicable dependencies.
5. Compare the resulting distributions with the manuscript's results tables.
6. Consult S4–S8 to examine competing interpretations, traceability and illustrative applications.

The expected documentary distribution is AC = 18, EC = 8, UR = 7 and GL = 0. The four constructed boundary cases must not be included in the count of 33 documentary questions. Reproducing the counts does not independently validate the underlying regulatory interpretations.

## Scope and limitations

- This is a bounded documentary and methodological assessment, not an exhaustive review of all applicable standards or regulatory instruments.
- The assessment was conducted by a single assessor; inter-assessor reliability was not evaluated.
- Three constructed healthcare scenarios and a publicly documented FDA vulnerability and remediation case illustrate RATF. They do not establish practical effectiveness or clinical safety.
- The materials are research resources, not legal advice, clinical guidance or a certification of regulatory compliance.
- The documentary materials do not include patient-level data or licensed standards text.

## Citation

If you use RATF or the accompanying assessment materials in your research, please cite the manuscript:

> Kumar, M., et al. (2026). *Operationalising EU Medical Device Cybersecurity Guidance: A Regulatory-to-Assurance Traceability Framework*. Research manuscript.

When a publication DOI or archived artifact release becomes available, use that persistent identifier and the corresponding version of the materials.

## Acknowledgements and funding

This research builds on the MedSecurance project (European Union Horizon Europe programme, grant agreement No. 101095448).

## Contact

**Mahender Kumar**  
WMG, University of Warwick, United Kingdom  
mahender.kumar@warwick.ac.uk
