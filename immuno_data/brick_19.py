BRICK = {
    "brick_num": 19,
    "brick_title": "Biologic Agents",
    "games": [
        {
            "slug": "mab_naming_conventions",
            "title": "Monoclonal Antibody Naming Conventions",
            "subtitle": "Match each mAb class to its source, suffix, and immunogenicity",
            "categories": ["Source", "Name Suffix", "Immunogenicity"],
            "data": {
                "Murine mAb": {
                    "Source": "Entirely mouse-derived immunoglobulin",
                    "Name Suffix": "-omab",
                    "Immunogenicity": "100% murine; highest immunogenicity, largely abandoned"
                },
                "Chimeric mAb": {
                    "Source": "Mouse variable regions fused to human constant regions",
                    "Name Suffix": "-ximab (e.g. Cetuximab, Infliximab)",
                    "Immunogenicity": "~33% murine; intermediate immunogenicity"
                },
                "Humanized mAb": {
                    "Source": "Mouse hypervariable regions grafted onto human framework",
                    "Name Suffix": "-zumab (e.g. Trastuzumab, Tocilizumab)",
                    "Immunogenicity": "~10% murine; low immunogenicity"
                },
                "Human mAb": {
                    "Source": "Fully human immunoglobulin gene inserted into animal cells",
                    "Name Suffix": "-umab (e.g. Nivolumab, Omalizumab)",
                    "Immunogenicity": "0% murine; least antigenic"
                }
            }
        },
        {
            "slug": "mab_targets_and_indications",
            "title": "Monoclonal Antibodies: Targets and Uses",
            "subtitle": "Match each approved mAb to its molecular target and key indication",
            "categories": ["Target Molecule", "mAb Class", "Key Indication"],
            "data": {
                "Infliximab": {
                    "Target Molecule": "TNF-alpha (soluble and receptor-bound)",
                    "mAb Class": "Chimeric (-ximab)",
                    "Key Indication": "IBD, rheumatoid arthritis, ankylosing spondylitis, psoriasis"
                },
                "Omalizumab": {
                    "Target Molecule": "IgE (prevents binding to mast cells)",
                    "mAb Class": "Human (-umab)",
                    "Key Indication": "Allergic asthma, chronic idiopathic urticaria, nasal polyps"
                },
                "Secukinumab": {
                    "Target Molecule": "Interleukin-17A",
                    "mAb Class": "Human (-umab)",
                    "Key Indication": "Psoriasis, ankylosing spondylitis, psoriatic arthritis"
                },
                "Tocilizumab": {
                    "Target Molecule": "Interleukin-6 receptor",
                    "mAb Class": "Humanized (-zumab)",
                    "Key Indication": "Giant cell arteritis, RA, cytokine release syndrome"
                },
                "Canakinumab": {
                    "Target Molecule": "Interleukin-1 beta",
                    "mAb Class": "Human (-umab)",
                    "Key Indication": "CAPS, TRAPS, familial Mediterranean fever, HIDS"
                }
            }
        },
        {
            "slug": "targeted_biologic_mechanisms",
            "title": "Mechanisms of Targeted Biologics",
            "subtitle": "Match each agent to its molecular structure and mechanism",
            "categories": ["Molecular Type", "Molecular Target", "Net Effect"],
            "data": {
                "Etanercept": {
                    "Molecular Type": "TNF receptor extracellular domain fused to IgG1 Fc",
                    "Molecular Target": "Soluble TNF-alpha and TNF-beta",
                    "Net Effect": "Acts as a decoy receptor, neutralizing free TNF"
                },
                "Abatacept": {
                    "Molecular Type": "CTLA-4 extracellular domain fused to IgG Fc",
                    "Molecular Target": "B7 (CD80/CD86) on antigen-presenting cells",
                    "Net Effect": "Blocks CD28 costimulation, preventing T-cell activation"
                },
                "Anakinra": {
                    "Molecular Type": "Recombinant IL-1 receptor antagonist protein",
                    "Molecular Target": "IL-1 receptor (competitive)",
                    "Net Effect": "Blocks IL-1 signaling; crosses the blood-brain barrier"
                },
                "Tocilizumab": {
                    "Molecular Type": "Humanized monoclonal antibody",
                    "Molecular Target": "IL-6 receptor",
                    "Net Effect": "Prevents IL-6 from driving inflammation"
                }
            }
        },
        {
            "slug": "side_effects_and_mitigation",
            "title": "Adverse Effects and Their Mitigation",
            "subtitle": "Match each biologic risk to its mechanism and screening strategy",
            "categories": ["Adverse Effect", "Underlying Mechanism", "Mitigation / Screening"],
            "data": {
                "Latent infection reactivation": {
                    "Adverse Effect": "Reactivation of latent tuberculosis or hepatitis B",
                    "Underlying Mechanism": "Loss of immune surveillance of dormant pathogens",
                    "Mitigation / Screening": "Tuberculin skin test/IGRA + hepatitis B and C serology before starting"
                },
                "Drug-induced lupus": {
                    "Adverse Effect": "Systemic lupus erythematosus-like syndrome",
                    "Underlying Mechanism": "Most associated with anti-TNF biologics",
                    "Mitigation / Screening": "Check baseline ANA titers before initiating therapy"
                },
                "Serious infection": {
                    "Adverse Effect": "Increased susceptibility to pneumococcus, influenza, HPV, zoster",
                    "Underlying Mechanism": "General immunosuppression from cytokine blockade",
                    "Mitigation / Screening": "Complete indicated vaccinations before beginning treatment"
                },
                "Bone marrow suppression": {
                    "Adverse Effect": "Cytopenias from reduced hematopoiesis",
                    "Underlying Mechanism": "Marrow-suppressive effect of the biologic",
                    "Mitigation / Screening": "Baseline and periodic complete blood count monitoring"
                },
                "Demyelinating syndrome": {
                    "Adverse Effect": "New or worsening CNS demyelination",
                    "Underlying Mechanism": "Anti-TNF agents can trigger demyelinating disease",
                    "Mitigation / Screening": "Avoid in multiple sclerosis; monitor neurologic symptoms"
                }
            }
        }
    ]
}
