BRICK = {
    "brick_num": 14,
    "brick_title": "Inborn Errors of Adaptive Immunity (1 of 2)",
    "games": [
        {
            "slug": "iei_genes_inheritance",
            "images": {"DiGeorge Syndrome": "pic_img/fig-immuno-14-04.jpg"},
            "title": "The Five IEIs: Genes & Inheritance",
            "subtitle": "Match each inborn error of immunity to its defective gene, inheritance, and affected lymphocytes",
            "categories": ["Defective Gene / Protein", "Inheritance Pattern", "Lymphocytes Primarily Affected"],
            "data": {
                "X-linked Agammaglobulinemia (XLA)": {
                    "Defective Gene / Protein": "BTK (Bruton tyrosine kinase)",
                    "Inheritance Pattern": "X-linked recessive; almost exclusively males",
                    "Lymphocytes Primarily Affected": "Mature B cells absent; T cells normal"
                },
                "DiGeorge Syndrome": {
                    "Defective Gene / Protein": "22q11 microdeletion (neural crest migration)",
                    "Inheritance Pattern": "Not inherited; sporadic de novo deletion",
                    "Lymphocytes Primarily Affected": "T cells decreased or absent; B cells present"
                },
                "X-linked SCID": {
                    "Defective Gene / Protein": "IL2RG (common gamma chain of cytokine receptors)",
                    "Inheritance Pattern": "X-linked recessive; ~50% of SCID cases",
                    "Lymphocytes Primarily Affected": "T and NK cells absent; B cells dysfunctional"
                },
                "Chronic Mucocutaneous Candidiasis (CMCC)": {
                    "Defective Gene / Protein": "AIRE (autoimmune regulator)",
                    "Inheritance Pattern": "Autosomal recessive",
                    "Lymphocytes Primarily Affected": "T-cell dysfunction against Candida; autoreactive T cells"
                },
                "Ataxia Telangiectasia": {
                    "Defective Gene / Protein": "ATM (DNA damage detection and repair)",
                    "Inheritance Pattern": "Autosomal recessive",
                    "Lymphocytes Primarily Affected": "Both T and B cells affected to varying degrees"
                }
            }
        },
        {
            "slug": "iei_clinical_presentation",
            "images": {"DiGeorge Syndrome": "pic_img/fig-immuno-14-04.jpg"},
            "title": "IEIs: Presentation & Signature Findings",
            "subtitle": "Match each disorder to how it presents, its hallmark clue, and typical age of onset",
            "categories": ["Classic Presentation", "Signature Finding", "Typical Onset"],
            "data": {
                "X-linked Agammaglobulinemia (XLA)": {
                    "Classic Presentation": "Recurrent encapsulated-bacterial and enteroviral infections",
                    "Signature Finding": "Absent tonsils and lymph nodes; loss of germinal centers",
                    "Typical Onset": "Around 6 months, as maternal IgG wanes"
                },
                "DiGeorge Syndrome": {
                    "Classic Presentation": "Infections plus cardiac and craniofacial anomalies",
                    "Signature Finding": "Absent thymic shadow on infant chest x-ray",
                    "Typical Onset": "Newborn period with hypocalcemia or cardiac defect"
                },
                "Severe Combined Immunodeficiency (SCID)": {
                    "Classic Presentation": "Severe opportunistic infections and failure to thrive",
                    "Signature Finding": "Abnormal TREC newborn screen; lymphopenia",
                    "Typical Onset": "Early infancy, under 6 months of age"
                },
                "Chronic Mucocutaneous Candidiasis (CMCC)": {
                    "Classic Presentation": "Persistent Candida of oral cavity, nails, and skin",
                    "Signature Finding": "Little or no inflammation on Candida skin test",
                    "Typical Onset": "Childhood, often with endocrine insufficiency"
                },
                "Ataxia Telangiectasia": {
                    "Classic Presentation": "Ataxia and telangiectasias with sinopulmonary infections",
                    "Signature Finding": "Spider veins on conjunctiva; granuloma to live rubella vaccine",
                    "Typical Onset": "Ataxia by age 2; telangiectasias by 3-6 years"
                }
            }
        },
        {
            "slug": "scid_subtypes",
            "title": "SCID & Combined Immunodeficiency Subtypes",
            "subtitle": "Distinguish the combined immunodeficiencies by defect, mechanism, and cell finding",
            "categories": ["Defective Gene / Enzyme", "Key Mechanism", "Distinctive Cell Finding"],
            "data": {
                "X-linked SCID": {
                    "Defective Gene / Enzyme": "IL2RG common gamma chain",
                    "Key Mechanism": "Loss of shared receptor for IL-2, 4, 7, 9, 15, 21",
                    "Distinctive Cell Finding": "NK cells absent; B cells present but dysfunctional"
                },
                "ADA Deficiency SCID": {
                    "Defective Gene / Enzyme": "Adenosine deaminase",
                    "Key Mechanism": "Toxic metabolites accumulate and poison lymphocytes",
                    "Distinctive Cell Finding": "Neutropenia; T, B, and NK cells all absent"
                },
                "RAG Deficiency SCID": {
                    "Defective Gene / Enzyme": "RAG1 / RAG2 recombinase",
                    "Key Mechanism": "Cannot cut and join V(D)J segments; no TCR or BCR",
                    "Distinctive Cell Finding": "T and B cells absent; NK cells present"
                },
                "Bare Lymphocyte Syndrome II": {
                    "Defective Gene / Enzyme": "MHC class II expression",
                    "Key Mechanism": "MHC II not expressed; no signal for CD4 selection",
                    "Distinctive Cell Finding": "CD4+ T cells absent; NK cell levels normal"
                }
            }
        },
        {
            "slug": "iei_diagnostic_workup",
            "title": "Diagnostic Workup of IEIs",
            "subtitle": "Match each test to what it detects and the disorder it helps diagnose",
            "categories": ["Test / Screen", "What It Detects", "Disorder It Helps Diagnose"],
            "data": {
                "TREC assay": {
                    "Test / Screen": "Universal newborn screen for SCID",
                    "What It Detects": "DNA circles excised during T-cell V(D)J recombination",
                    "Disorder It Helps Diagnose": "Severe combined immunodeficiency"
                },
                "22q11 FISH probe": {
                    "Test / Screen": "Fluorescence in situ hybridization on chromosome 22",
                    "What It Detects": "Microdeletion at the 22q11 locus",
                    "Disorder It Helps Diagnose": "DiGeorge syndrome"
                },
                "Candida skin test": {
                    "Test / Screen": "Intradermal Candida antigen challenge",
                    "What It Detects": "Absent inflammatory response to Candida",
                    "Disorder It Helps Diagnose": "Chronic mucocutaneous candidiasis"
                },
                "Chest x-ray": {
                    "Test / Screen": "Infant chest radiograph",
                    "What It Detects": "Absence of the normal thymic shadow",
                    "Disorder It Helps Diagnose": "T-cell deficiency such as DiGeorge"
                },
                "Serum immunoglobulin panel": {
                    "Test / Screen": "Quantitative antibody-class measurement",
                    "What It Detects": "Low levels of all immunoglobulin classes",
                    "Disorder It Helps Diagnose": "X-linked agammaglobulinemia"
                },
                "Post-vaccine antibody titers": {
                    "Test / Screen": "IgG response after vaccination at 6 months",
                    "What It Detects": "Poor antibody responses to given vaccines",
                    "Disorder It Helps Diagnose": "Ataxia telangiectasia"
                }
            }
        }
    ]
}
