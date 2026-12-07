BRICK = {
    "brick_num": 10,
    "brick_title": "Cell-Mediated Immunity",
    "games": [
        {
            "slug": "cmi_effector_cells",
            "images": {"Natural Killer (NK) Cell": "pic_img/fig-immuno-01-04-e.jpg"},
            "title": "Effector Cells of Cell-Mediated Immunity",
            "subtitle": "Match each effector cell to its target, key molecule, and signature action",
            "categories": ["Primary Target", "Key Effector Molecule", "Signature Action"],
            "data": {
                "CD8+ Cytotoxic T Cell (CTL)": {
                    "Primary Target": "Intracellular-infected and malignant cells",
                    "Key Effector Molecule": "Perforin, granzymes, and Fas ligand",
                    "Signature Action": "Directly induces apoptosis of the target cell"
                },
                "Th1 Cell": {
                    "Primary Target": "Intracellular pathogens inside macrophages",
                    "Key Effector Molecule": "IFN-gamma and CD40L",
                    "Signature Action": "Activates macrophages to kill phagocytosed microbes"
                },
                "Th2 Cell": {
                    "Primary Target": "Parasitic helminths (worms)",
                    "Key Effector Molecule": "IL-4, IL-5, and IL-13",
                    "Signature Action": "Enhances eosinophil and mast cell function"
                },
                "Th17 Cell": {
                    "Primary Target": "Extracellular bacteria and fungi",
                    "Key Effector Molecule": "IL-17 family cytokines",
                    "Signature Action": "Recruits neutrophils to the site of infection"
                },
                "Natural Killer (NK) Cell": {
                    "Primary Target": "Cells with reduced MHC I or IgG-coated cells",
                    "Key Effector Molecule": "Perforin, granzymes, and CD16",
                    "Signature Action": "Kills without prior sensitization; performs ADCC"
                }
            }
        },
        {
            "slug": "cmi_cytokines",
            "title": "Cytokines That Direct Cell-Mediated Immunity",
            "subtitle": "Match each cytokine to its main target cell, key effect, and host-defense role",
            "categories": ["Principal Target Cell", "Key Effect", "Host-Defense Context"],
            "data": {
                "IFN-gamma": {
                    "Principal Target Cell": "Macrophage",
                    "Key Effect": "Activates microbicidal killing via ROS and nitric oxide",
                    "Host-Defense Context": "Intracellular pathogens such as tuberculosis"
                },
                "IL-4": {
                    "Principal Target Cell": "B cell",
                    "Key Effect": "Drives class switching to IgE",
                    "Host-Defense Context": "Arms mast cells and eosinophils against helminths"
                },
                "IL-5": {
                    "Principal Target Cell": "Eosinophil",
                    "Key Effect": "Activates eosinophils and promotes their proliferation",
                    "Host-Defense Context": "Most direct anti-eosinophil signal in worm defense"
                },
                "IL-13": {
                    "Principal Target Cell": "Intestinal epithelium and macrophages",
                    "Key Effect": "Increases mucus and peristalsis; promotes M2 macrophages",
                    "Host-Defense Context": "Worm expulsion and tissue repair"
                },
                "IL-17": {
                    "Principal Target Cell": "Neutrophil (via stromal cells)",
                    "Key Effect": "Induces IL-6, IL-8, and defensins",
                    "Host-Defense Context": "Extracellular bacteria and fungi"
                }
            }
        },
        {
            "slug": "cytotoxic_killing_pathways",
            "title": "Cytotoxic Killing and ADCC Pathways",
            "subtitle": "Match each killing pathway to its trigger, molecules, and outcome",
            "categories": ["Recognition / Trigger", "Key Molecules", "Result"],
            "data": {
                "CTL Perforin/Granzyme": {
                    "Recognition / Trigger": "Peptide-MHC I recognized by TCR and CD8",
                    "Key Molecules": "Perforin pores plus granzymes",
                    "Result": "Caspase-driven apoptosis with no inflammation"
                },
                "CTL Fas/FasL": {
                    "Recognition / Trigger": "FasL on the CTL binds Fas on the target",
                    "Key Molecules": "Fas death receptor and caspase-3",
                    "Result": "Apoptosis without release of DAMPs"
                },
                "NK 'Missing-Self' Killing": {
                    "Recognition / Trigger": "Reduced MHC I or stress ligands on abnormal cells",
                    "Key Molecules": "Perforin and granzymes",
                    "Result": "Kills abnormal cells without prior sensitization"
                },
                "Eosinophil ADCC": {
                    "Recognition / Trigger": "IgE bound to helminth via FcepsilonR1",
                    "Key Molecules": "Major basic protein and eosinophil peroxidase",
                    "Result": "Degranulation directly kills the helminth"
                },
                "NK ADCC": {
                    "Recognition / Trigger": "IgG-coated target recognized by CD16",
                    "Key Molecules": "CD16 (FcgammaRIIIA), perforin, granzymes",
                    "Result": "Degranulation and apoptosis of the antibody-coated cell"
                }
            }
        },
        {
            "slug": "cmi_clinical_correlations",
            "title": "Clinical Correlations in Cell-Mediated Immunity",
            "subtitle": "Match each condition to its mechanism, immune consequence, and clinical picture",
            "categories": ["Underlying Mechanism", "Immune Consequence", "Associated Clinical Picture"],
            "data": {
                "AD-Hyper-IgE Syndrome (STAT3)": {
                    "Underlying Mechanism": "Loss-of-function STAT3 impairs Th17 differentiation",
                    "Immune Consequence": "Low IL-17 and impaired neutrophil recruitment",
                    "Associated Clinical Picture": "Recurrent S. aureus skin and lung abscesses"
                },
                "IFN-gamma Receptor Deficiency": {
                    "Underlying Mechanism": "Cannot respond to IFN-gamma",
                    "Immune Consequence": "Failure to activate macrophages",
                    "Associated Clinical Picture": "Severe disease from live TB (BCG) vaccine"
                },
                "HIV / AIDS": {
                    "Underlying Mechanism": "Depletion of CD4+ helper T cells",
                    "Immune Consequence": "Loss of cell-mediated coordination",
                    "Associated Clinical Picture": "Pneumocystis jirovecii and Cryptococcus infections"
                },
                "Th17-Driven Autoimmunity": {
                    "Underlying Mechanism": "Excess pro-inflammatory IL-17",
                    "Immune Consequence": "Chronic inflammatory tissue damage",
                    "Associated Clinical Picture": "Rheumatoid arthritis, lupus, multiple sclerosis"
                }
            }
        }
    ]
}
