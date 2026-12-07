BRICK = {
    "brick_num": 1,
    "brick_title": "Introduction to the Immune System",
    "games": [
        {
            "slug": "innate_immune_cells",
            "images": {"Neutrophil": "pic_img/impic-099.jpg", "Macrophage": "pic_img/fig-immuno-01-04.jpg", "Eosinophil": "pic_img/fig-immuno-01-04-b.jpg", "Basophil": "pic_img/fig-immuno-01-04-c.jpg", "Mast cell": "pic_img/fig-immuno-01-04-d.jpg", "Natural killer cell": "pic_img/fig-immuno-01-04-e.jpg"},
            "title": "Innate Immune Cells",
            "subtitle": "Match each innate immune cell to its class, function, and key feature",
            "categories": ["Cell Class", "Signature Function", "Key Feature"],
            "data": {
                "Macrophage": {
                    "Cell Class": "Phagocyte and antigen-presenting cell",
                    "Signature Function": "Engulfs bacteria, debris, and aged red blood cells",
                    "Key Feature": "Differentiates from circulating monocytes"
                },
                "Neutrophil": {
                    "Cell Class": "Phagocytic granulocyte",
                    "Signature Function": "First responder to a site of inflammation",
                    "Key Feature": "Survives only a few hours in tissue"
                },
                "Eosinophil": {
                    "Cell Class": "Anti-parasitic granulocyte",
                    "Signature Function": "Defends against parasitic infections",
                    "Key Feature": "Releases major basic protein (helminthotoxin)"
                },
                "Basophil": {
                    "Cell Class": "Allergy-driving granulocyte",
                    "Signature Function": "Participates in allergic reactions",
                    "Key Feature": "Granules release histamine and heparin"
                },
                "Mast cell": {
                    "Cell Class": "Tissue-resident sentinel cell",
                    "Signature Function": "Aids tissue repair and hypersensitivity reactions",
                    "Key Feature": "IgE-activated; releases leukotrienes and tryptase"
                },
                "Natural killer cell": {
                    "Cell Class": "Innate lymphoid cell",
                    "Signature Function": "Kills virus-infected and cancerous cells",
                    "Key Feature": "Has no antigen-specific receptors"
                }
            }
        },
        {
            "slug": "barriers_and_antimicrobials",
            "images": {"Cilia": "pic_img/fig-immuno-01-03.jpg"},
            "title": "Physical Barriers and Antimicrobials",
            "subtitle": "Sort each first-line defense by its type, mechanism, and detail",
            "categories": ["Type", "Mechanism", "Detail"],
            "data": {
                "Defensins": {
                    "Type": "Chemical antimicrobial peptide",
                    "Mechanism": "Form pores in microbial membranes",
                    "Detail": "Family of cationic peptides that lyse microbes"
                },
                "Lysozyme": {
                    "Type": "Antimicrobial enzyme",
                    "Mechanism": "Breaks down peptidoglycan",
                    "Detail": "Targets the bacterial cell wall"
                },
                "Lactoferrin": {
                    "Type": "Antimicrobial protein",
                    "Mechanism": "Binds and sequesters iron",
                    "Detail": "Starves bacteria of an essential nutrient"
                },
                "Peristalsis": {
                    "Type": "Mechanical barrier (GI tract)",
                    "Mechanism": "Empties intestinal contents",
                    "Detail": "Muscular waves move contents along"
                },
                "Cilia": {
                    "Type": "Mechanical barrier (airway)",
                    "Mechanism": "Sweep mucus and particles upward",
                    "Detail": "Hair-like protrusions on airway cells"
                }
            }
        },
        {
            "slug": "immune_receptors_and_molecules",
            "title": "Immune Receptors and Soluble Molecules",
            "subtitle": "Match each molecule to what it is, what it recognizes, and its role",
            "categories": ["What It Is", "Recognizes", "Role"],
            "data": {
                "Pattern recognition receptor": {
                    "What It Is": "Innate immune receptor",
                    "Recognizes": "PAMPs and DAMPs (broad patterns)",
                    "Role": "Cannot distinguish between pathogen species"
                },
                "B-cell receptor": {
                    "What It Is": "B-cell antigen receptor",
                    "Recognizes": "A single specific antigen, including free antigen",
                    "Role": "Can be secreted as antibody"
                },
                "T-cell receptor": {
                    "What It Is": "T-cell antigen receptor",
                    "Recognizes": "Peptide only when loaded onto MHC",
                    "Role": "MHC-restricted recognition"
                },
                "Antibody": {
                    "What It Is": "Secreted product of plasma cells",
                    "Recognizes": "Extracellular antigen in body fluids",
                    "Role": "Opsonizes pathogens and activates complement"
                },
                "Complement": {
                    "What It Is": "Cascade of soluble plasma proteins",
                    "Recognizes": "Certain pathogen surfaces",
                    "Role": "Directly attacks and lyses pathogens"
                },
                "Cytokine": {
                    "What It Is": "Secreted signaling molecule",
                    "Recognizes": "Target-cell receptors (auto-, para-, endocrine)",
                    "Role": "Coordinates activity between immune cells"
                }
            }
        },
        {
            "slug": "mhc_and_effector_cells",
            "images": {"Macrophage (APC)": "pic_img/fig-immuno-01-04.jpg", "Natural killer cell": "pic_img/fig-immuno-01-04-e.jpg"},
            "title": "MHC Restriction and Effector Cells",
            "subtitle": "Match each cell to its MHC use, activating signal, and effector action",
            "categories": ["MHC Restriction", "Activating Signal", "Effector Action"],
            "data": {
                "Cytotoxic T cell": {
                    "MHC Restriction": "Reads peptide on MHC class I",
                    "Activating Signal": "Detects viral or abnormal peptides in a cell",
                    "Effector Action": "Induces apoptosis via perforin and granzymes"
                },
                "Helper T cell": {
                    "MHC Restriction": "Reads peptide on MHC class II",
                    "Activating Signal": "Antigen presented by an APC",
                    "Effector Action": "Secretes cytokines that direct other cells"
                },
                "Regulatory T cell": {
                    "MHC Restriction": "Antigen-specific T lymphocyte",
                    "Activating Signal": "Cues that an infection has been cleared",
                    "Effector Action": "Downregulates the immune response"
                },
                "B cell / plasma cell": {
                    "MHC Restriction": "MHC-independent; BCR binds free antigen",
                    "Activating Signal": "Direct binding of antigen by the BCR",
                    "Effector Action": "Secretes antibodies (humoral immunity)"
                },
                "Macrophage (APC)": {
                    "MHC Restriction": "Expresses MHC class II as an APC",
                    "Activating Signal": "Engulfs and processes extracellular antigen",
                    "Effector Action": "Presents antigen and phagocytoses pathogens"
                },
                "Natural killer cell": {
                    "MHC Restriction": "MHC-independent innate killer",
                    "Activating Signal": "Detects stressed or antibody-bound cells",
                    "Effector Action": "Kills targets with perforin and granzymes"
                }
            }
        }
    ]
}
