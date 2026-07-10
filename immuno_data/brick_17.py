BRICK = {
    "brick_num": 17,
    "brick_title": "Diagnostic Laboratory Immunology",
    "games": [
        {
            "slug": "antibody_based_tests",
            "title": "Antibody-Based Tests",
            "subtitle": "Match each antibody-based assay to how it works and where it is used",
            "categories": ["What It Measures", "Result Readout", "Example Application"],
            "data": {
                "Agglutination": {
                    "What It Measures": "Presence of antigens; low sensitivity",
                    "Result Readout": "Visible clumping from immune-complex formation",
                    "Example Application": "ABO and Rh blood typing"
                },
                "Immunofluorescence (ANA)": {
                    "What It Measures": "Location of surface-bound antigens; varied sensitivity",
                    "Result Readout": "Fluorescent staining in characteristic patterns",
                    "Example Application": "Antinuclear antibody screen for autoimmunity"
                },
                "ELISA": {
                    "What It Measures": "Quantity of soluble antigen; high sensitivity (~0.1 ng)",
                    "Result Readout": "Color intensity of a solution",
                    "Example Application": "HIV screening"
                },
                "Western Blot": {
                    "What It Measures": "Multiple antibody-antigen interactions by molecular weight",
                    "Result Readout": "Dark bands on a membrane",
                    "Example Application": "Lyme disease and Creutzfeldt-Jakob confirmation"
                }
            }
        },
        {
            "slug": "cd_markers_flow",
            "title": "CD Markers in Flow Cytometry",
            "subtitle": "Match each Cluster of Differentiation marker to its cell and protein function",
            "categories": ["Cell Population Marked", "Protein Function"],
            "data": {
                "CD3": {
                    "Cell Population Marked": "Total T cells",
                    "Protein Function": "Part of the TCR complex; signal transduction"
                },
                "CD4": {
                    "Cell Population Marked": "Helper T cells",
                    "Protein Function": "Co-receptor for MHC class II"
                },
                "CD8": {
                    "Cell Population Marked": "Cytotoxic T cells",
                    "Protein Function": "Co-receptor for MHC class I"
                },
                "CD16": {
                    "Cell Population Marked": "NK cells",
                    "Protein Function": "Fc-gamma receptor involved in ADCC"
                },
                "CD19": {
                    "Cell Population Marked": "Total B cells",
                    "Protein Function": "Drives B-cell development and activation"
                },
                "CD14": {
                    "Cell Population Marked": "Macrophages",
                    "Protein Function": "Receptor for PAMPs"
                }
            }
        },
        {
            "slug": "functional_cell_assays",
            "title": "Cell-Based Functional Assays",
            "subtitle": "Match each functional assay to what it tests, its method, and the defect it reveals",
            "categories": ["Function Assessed", "How It Works", "Deficiency Detected"],
            "data": {
                "Flow Cytometry": {
                    "Function Assessed": "Counts and identifies cell populations",
                    "How It Works": "Lasers measure cell size (FSC) and granularity (SSC)",
                    "Deficiency Detected": "SCID (loss of T and NK cells)"
                },
                "Chromium-51 Release Assay": {
                    "Function Assessed": "Cytotoxic killing by CTLs and NK cells",
                    "How It Works": "Killed labeled target cells release radioactive 51Cr",
                    "Deficiency Detected": "Impaired cell-mediated cytotoxicity"
                },
                "IFN-gamma Release Assay (IGRA)": {
                    "Function Assessed": "T-cell response to tuberculosis antigens",
                    "How It Works": "Measures IFN-gamma after TB antigen exposure",
                    "Deficiency Detected": "Latent or active tuberculosis"
                },
                "DHR Oxidative Burst Assay": {
                    "Function Assessed": "Neutrophil oxidative burst capacity",
                    "How It Works": "PMA-stimulated neutrophils oxidize DHR to rhodamine",
                    "Deficiency Detected": "Chronic granulomatous disease"
                },
                "Mitogen Stimulation Assay": {
                    "Function Assessed": "Polyclonal lymphocyte activation and proliferation",
                    "How It Works": "Plant lectins (PHA, ConA) activate cells nonspecifically",
                    "Deficiency Detected": "Profound T-cell lymphopenia"
                }
            }
        },
        {
            "slug": "nucleic_acid_tests",
            "title": "Nucleic Acid-Based Tests",
            "subtitle": "Match each DNA/RNA-based test to what it detects and its clinical use",
            "categories": ["What It Detects or Quantifies", "Clinical Application"],
            "data": {
                "Polymerase Chain Reaction (PCR)": {
                    "What It Detects or Quantifies": "Amplifies specific DNA segments",
                    "Clinical Application": "Quantifies gene expression and identifies mutations"
                },
                "Neonatal TREC Screening": {
                    "What It Detects or Quantifies": "T-cell receptor excision circles from V(D)J recombination",
                    "Clinical Application": "Newborn screen for T-cell maturation disorders"
                },
                "KREC Testing": {
                    "What It Detects or Quantifies": "Kappa-light chain recombination excision circles",
                    "Clinical Application": "Confirms normal B-cell receptor development"
                },
                "Whole-Exome Sequencing": {
                    "What It Detects or Quantifies": "All protein-encoding genes in the genome",
                    "Clinical Application": "Diagnoses inborn errors of immunity"
                },
                "IFN-Stimulated Gene Assay": {
                    "What It Detects or Quantifies": "Transcriptional response downstream of type I IFN",
                    "Clinical Application": "Measures hard-to-detect type I interferon activity"
                }
            }
        }
    ]
}
