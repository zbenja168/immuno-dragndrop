BRICK = {
    "brick_num": 4,
    "brick_title": "Complement System",
    "games": [
        {
            "slug": "activation_pathways",
            "title": "The Complement Activation Pathways",
            "subtitle": "Match each pathway to its trigger, components, and clinical link",
            "categories": ["Initiating Trigger", "Distinctive Components", "Key Clinical Association"],
            "data": {
                "Classical Pathway": {
                    "Initiating Trigger": "IgG or IgM antibody, or CRP, bound to a pathogen",
                    "Distinctive Components": "C1 complex: C1q, C1r, and C1s",
                    "Key Clinical Association": "Activity measured by the CH50 assay"
                },
                "Lectin Pathway": {
                    "Initiating Trigger": "Mannose-binding lectin binds mannose sugars on microbes",
                    "Distinctive Components": "MBL and MASP serine proteases",
                    "Key Clinical Association": "Antibody-independent innate pattern recognition"
                },
                "Alternative Pathway": {
                    "Initiating Trigger": "Spontaneous C3 hydrolysis (tickover) on surfaces",
                    "Distinctive Components": "Factor B, Factor D, and properdin",
                    "Key Clinical Association": "Properdin loss raises Neisseria infection risk"
                },
                "Terminal Pathway (Shared)": {
                    "Initiating Trigger": "C5b released when C5 convertase cleaves C5",
                    "Distinctive Components": "C6, C7, C8, and multiple C9",
                    "Key Clinical Association": "Deficiency causes recurrent Neisseria despite vaccines"
                }
            }
        },
        {
            "slug": "complement_functions",
            "title": "Functions of the Complement System",
            "subtitle": "Match each complement function to its mediators, mechanism, and outcome",
            "categories": ["Key Mediators", "Mechanism", "Outcome"],
            "data": {
                "Opsonization": {
                    "Key Mediators": "C3b and iC3b",
                    "Mechanism": "Coat pathogen; bound by CR1 on phagocytes",
                    "Outcome": "Enhanced phagocytosis of the microbe"
                },
                "Lysis": {
                    "Key Mediators": "Membrane attack complex (C5b-C9)",
                    "Mechanism": "Pore inserts into the lipid bilayer",
                    "Outcome": "Osmotic destruction of the microbe"
                },
                "Inflammation": {
                    "Key Mediators": "C5a, C3a, and C4a",
                    "Mechanism": "Mast cell degranulation; increased vascular permeability",
                    "Outcome": "Leukocyte recruitment and migration"
                },
                "Immune Complex Clearance": {
                    "Key Mediators": "C3b bound by erythrocyte CR1",
                    "Mechanism": "Red cells shuttle complexes to liver and spleen",
                    "Outcome": "Kupffer cells strip and destroy complexes"
                },
                "Apoptotic Cell Removal": {
                    "Key Mediators": "C1q and MBL",
                    "Mechanism": "Bind apoptotic cell surfaces, flag for phagocytes",
                    "Outcome": "Clearance of self-derived cellular debris"
                },
                "B Cell Activation": {
                    "Key Mediators": "C3d",
                    "Mechanism": "Co-stimulates B cells during antigen recognition",
                    "Outcome": "Stronger antibody responses"
                }
            }
        },
        {
            "slug": "deficiencies_disorders",
            "images": {"Hereditary Angioedema": "pic_img/fig-immuno-04-07.jpg"},
            "title": "Complement Deficiencies and Regulatory Disorders",
            "subtitle": "Match each disorder to its defective protein, presentation, and workup",
            "categories": ["Deficient Protein", "Clinical Presentation", "Diagnosis or Treatment"],
            "data": {
                "Hereditary Angioedema": {
                    "Deficient Protein": "C1 esterase inhibitor (C1-INH)",
                    "Clinical Presentation": "Non-itchy swelling; no urticaria; antihistamine-resistant",
                    "Diagnosis or Treatment": "Low C4; treat with recombinant C1-INH"
                },
                "Paroxysmal Nocturnal Hemoglobinuria": {
                    "Deficient Protein": "DAF (CD55) and CD59",
                    "Clinical Presentation": "Dark morning urine, fatigue, thrombosis",
                    "Diagnosis or Treatment": "Flow cytometry; treat with eculizumab"
                },
                "Terminal Pathway Deficiency": {
                    "Deficient Protein": "Any of C5 through C9",
                    "Clinical Presentation": "Recurrent Neisseria despite full vaccination",
                    "Diagnosis or Treatment": "Cannot form the membrane attack complex"
                },
                "C3 Deficiency": {
                    "Deficient Protein": "C3, a shared component",
                    "Clinical Presentation": "Severe, recurrent encapsulated bacterial infections",
                    "Diagnosis or Treatment": "Loss of opsonization; most severe deficiency"
                },
                "Early Classical Deficiency": {
                    "Deficient Protein": "C1q (also C2 or C4)",
                    "Clinical Presentation": "Lupus-like autoimmune disease",
                    "Diagnosis or Treatment": "Poor clearance of immune complexes and debris"
                }
            }
        },
        {
            "slug": "fragments_roles",
            "title": "Complement Fragments and Their Roles",
            "subtitle": "Match each fragment to its function, origin, and key feature",
            "categories": ["Primary Function", "Origin", "Key Note"],
            "data": {
                "C3b": {
                    "Primary Function": "Opsonin; helps build the C5 convertase",
                    "Origin": "Cleaved from C3 by C3 convertase",
                    "Key Note": "Recognized by CR1; common to all pathways"
                },
                "C5a": {
                    "Primary Function": "Most potent anaphylatoxin and chemoattractant",
                    "Origin": "Cleaved from C5 by C5 convertase",
                    "Key Note": "Recruits and activates neutrophils and monocytes"
                },
                "C4b": {
                    "Primary Function": "Part of classical and lectin C3 convertase",
                    "Origin": "Cleaved from C4 by C1s or MASPs",
                    "Key Note": "Binds C2b to form C4b2b"
                },
                "Bb": {
                    "Primary Function": "Enzymatic subunit of the alternative convertase",
                    "Origin": "Cleaved from Factor B by Factor D",
                    "Key Note": "Held on C3b and stabilized by properdin"
                },
                "C9": {
                    "Primary Function": "Polymerizes to form the lytic pore",
                    "Origin": "Recruited during the terminal pathway",
                    "Key Note": "Multiple copies complete the MAC"
                },
                "MASPs": {
                    "Primary Function": "Serine proteases that cleave C4 and C2",
                    "Origin": "Activated when MBL binds a microbe",
                    "Key Note": "Unique to the lectin pathway"
                }
            }
        }
    ]
}
