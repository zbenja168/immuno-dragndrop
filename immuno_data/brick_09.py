BRICK = {
    "brick_num": 9,
    "brick_title": "T Cell Development, Activation, and Differentiation",
    "games": [
        {
            "slug": "thymocyte_maturation",
            "title": "Thymocyte Maturation Stages",
            "subtitle": "Match each developing T cell to its phenotype, defining event, and fate",
            "categories": ["Coreceptor Phenotype", "Defining Event", "MHC Restriction / Fate"],
            "data": {
                "Double-negative (DN) thymocyte": {
                    "Coreceptor Phenotype": "CD4-negative and CD8-negative",
                    "Defining Event": "V(D)J recombination builds the TCR (beta then alpha)",
                    "MHC Restriction / Fate": "No MHC restriction yet; pre-selection"
                },
                "Double-positive (DP) thymocyte": {
                    "Coreceptor Phenotype": "CD4-positive and CD8-positive",
                    "Defining Event": "Undergoes both positive and negative selection",
                    "MHC Restriction / Fate": "Tested against both MHC class I and class II"
                },
                "CD4 single-positive cell": {
                    "Coreceptor Phenotype": "CD4-positive, CD8-negative",
                    "Defining Event": "Commits to the helper lineage after positive selection",
                    "MHC Restriction / Fate": "MHC class II-restricted; becomes a helper T cell"
                },
                "CD8 single-positive cell": {
                    "Coreceptor Phenotype": "CD8-positive, CD4-negative",
                    "Defining Event": "Commits to the cytotoxic lineage after positive selection",
                    "MHC Restriction / Fate": "MHC class I-restricted; becomes a cytotoxic T cell"
                }
            }
        },
        {
            "slug": "synapse_molecules",
            "title": "Molecules of the Immunological Synapse",
            "subtitle": "Match each T cell molecule to its ligand and role in activation",
            "categories": ["Ligand It Binds", "Role", "Result of Engagement"],
            "data": {
                "TCR": {
                    "Ligand It Binds": "Peptide-MHC complex",
                    "Role": "Antigen-specific recognition (signal 1)",
                    "Result of Engagement": "Triggers signaling via CD3, Lck, and Zap-70"
                },
                "CD4 co-receptor": {
                    "Ligand It Binds": "MHC class II",
                    "Role": "Marks and stabilizes helper T cells",
                    "Result of Engagement": "Recognition of antigen presented by APCs"
                },
                "CD8 co-receptor": {
                    "Ligand It Binds": "MHC class I",
                    "Role": "Marks and stabilizes cytotoxic T cells",
                    "Result of Engagement": "Recognition of infected or malignant cells"
                },
                "CD28": {
                    "Ligand It Binds": "B7 (CD80/CD86) on APCs",
                    "Role": "Costimulation required for priming",
                    "Result of Engagement": "Full activation and IL-2 production"
                },
                "PD-1": {
                    "Ligand It Binds": "PD-L1 / PD-L2",
                    "Role": "Inhibitory checkpoint",
                    "Result of Engagement": "Dampens T cell activation, especially in tissues"
                }
            }
        },
        {
            "slug": "helper_subsets",
            "title": "CD4+ Helper T Cell Subsets",
            "subtitle": "Match each subset to what induces it, what it secretes, and its job",
            "categories": ["Inducing Cytokines", "Signature Cytokines Secreted", "Primary Function"],
            "data": {
                "Th1 cell": {
                    "Inducing Cytokines": "IFN-gamma (from NK cells) and IL-12",
                    "Signature Cytokines Secreted": "IFN-gamma and IL-2",
                    "Primary Function": "Enhances response to intracellular pathogens and viruses"
                },
                "Th2 cell": {
                    "Inducing Cytokines": "IL-4 (from mast cells, eosinophils)",
                    "Signature Cytokines Secreted": "IL-4, IL-5, and IL-13",
                    "Primary Function": "Enhances response to parasitic worms (helminths)"
                },
                "Th17 cell": {
                    "Inducing Cytokines": "IL-1 and IL-6 (from dendritic cells, M1 macrophages)",
                    "Signature Cytokines Secreted": "IL-17",
                    "Primary Function": "Enhances neutrophil response to extracellular pathogens"
                },
                "Regulatory T cell (Treg)": {
                    "Inducing Cytokines": "TGF-beta",
                    "Signature Cytokines Secreted": "IL-10 and TGF-beta",
                    "Primary Function": "Suppresses immune responses and maintains tolerance"
                }
            }
        },
        {
            "slug": "key_molecules_clinical",
            "title": "Key Molecules and Their Clinical Links",
            "subtitle": "Match each molecule to where it acts, its role, and a clinical connection",
            "categories": ["Site / Cell of Action", "Normal Role", "Clinical Connection"],
            "data": {
                "AIRE": {
                    "Site / Cell of Action": "Thymic medullary epithelial cells",
                    "Normal Role": "Expresses tissue-restricted self-antigens for negative selection",
                    "Clinical Connection": "Loss-of-function causes APS-1 (candidiasis, adrenal and parathyroid failure)"
                },
                "S1P / S1P receptor 1": {
                    "Site / Cell of Action": "Gradient from lymphoid organs into blood",
                    "Normal Role": "Pulls activated effector T cells out of the SLOs",
                    "Clinical Connection": "Fingolimod modulates S1PR1 to treat multiple sclerosis"
                },
                "NFAT": {
                    "Site / Cell of Action": "Cytoplasm of an activated T cell",
                    "Normal Role": "Calcium-driven transcription of cytokines like IL-2",
                    "Clinical Connection": "Cyclosporine blocks its activation in transplant patients"
                },
                "CD28": {
                    "Site / Cell of Action": "Surface of a naive T cell",
                    "Normal Role": "Binds B7 to deliver costimulation during priming",
                    "Clinical Connection": "Loss-of-function causes severe HPV warts and high EBV/CMV"
                },
                "IL-2": {
                    "Site / Cell of Action": "Secreted by activated T cells",
                    "Normal Role": "Autocrine signal for T cell survival and proliferation",
                    "Clinical Connection": "Recombinant IL-2 is used to treat renal cell carcinoma"
                }
            }
        }
    ]
}
