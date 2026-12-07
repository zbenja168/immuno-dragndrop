BRICK = {
    "brick_num": 2,
    "brick_title": "Innate Receptors and Cytokines",
    "games": [
        {
            "slug": "cytokine_source_function",
            "title": "Cytokines: Source, Function, and Clinical Link",
            "subtitle": "Match each cytokine to what it does, who makes it, and its clinical association",
            "categories": ["Function", "Released by", "Clinical association"],
            "data": {
                "IL-1": {
                    "Function": "Enhances immune-cell migration; acts as a pyrogen",
                    "Released by": "Monocytes and macrophages",
                    "Clinical association": "Resets the hypothalamic temperature set-point"
                },
                "IL-6": {
                    "Function": "Induces fever and the acute-phase reaction",
                    "Released by": "Activated immune and stromal cells",
                    "Clinical association": "Main driver of acute-phase proteins"
                },
                "TNF-alpha": {
                    "Function": "Stimulates macrophage phagocytosis; can cause shock",
                    "Released by": "Macrophages and T cells",
                    "Clinical association": "Blocked by infliximab and etanercept"
                },
                "IFN-alpha/beta": {
                    "Function": "Antiviral; blocks viral replication in cells",
                    "Released by": "Virus-infected leukocytes and fibroblasts",
                    "Clinical association": "Used to treat chronic hepatitis B and C"
                },
                "IL-10": {
                    "Function": "Inhibits innate and adaptive cell activation",
                    "Released by": "Macrophages, dendritic cells, regulatory T cells",
                    "Clinical association": "Deficiency linked to IBD and autoimmunity"
                },
                "TGF-beta": {
                    "Function": "Suppresses immune cells; promotes wound healing",
                    "Released by": "Virtually all leukocytes",
                    "Clinical association": "Drives tissue repair and fibrosis"
                }
            }
        },
        {
            "slug": "innate_cells_molecules",
            "images": {"Neutrophil": "pic_img/impic-099.jpg", "Mast cell": "pic_img/fig-immuno-01-04-d.jpg", "Macrophage": "pic_img/fig-immuno-01-04.jpg", "Dendritic cell": "pic_img/fig-immuno-03-07.jpg", "NK cell": "pic_img/fig-immuno-01-04-e.jpg"},
            "title": "Cells and Molecules of the Innate Response",
            "subtitle": "Match each innate player to its role, key product, and distinctive fact",
            "categories": ["Role", "Key product", "Distinctive fact"],
            "data": {
                "Mast cell": {
                    "Role": "Granulocyte residing just below capillaries",
                    "Key product": "Histamine, bradykinin, leukotrienes, tryptase",
                    "Distinctive fact": "Also activated by tissue trauma and complement"
                },
                "Macrophage": {
                    "Role": "Phagocyte and antigen-presenting cell",
                    "Key product": "IL-1, IL-6, and TNF-alpha",
                    "Distinctive fact": "M2 subtype secretes IL-10 and TGF-beta to resolve"
                },
                "Dendritic cell": {
                    "Role": "Professional antigen-presenting cell",
                    "Key product": "Signals that mature and activate T cells",
                    "Distinctive fact": "Bridges the innate and adaptive systems"
                },
                "Neutrophil": {
                    "Role": "First-responder phagocyte",
                    "Key product": "Oxidative burst and phagocytosis",
                    "Distinctive fact": "Recruited by IL-8; peaks within hours"
                },
                "NK cell": {
                    "Role": "Lymphocyte that kills infected cells",
                    "Key product": "Perforin and granzymes",
                    "Distinctive fact": "Lacks antigen receptors; senses low MHC I"
                },
                "Complement": {
                    "Role": "Plasma protein cascade",
                    "Key product": "Membrane lysis and opsonization of microbes",
                    "Distinctive fact": "Also triggers inflammation and mast cells"
                }
            }
        },
        {
            "slug": "nk_cell_killing",
            "title": "NK-Cell Killing and Activation",
            "subtitle": "Match each factor to what it is, how it acts, and its result",
            "categories": ["What it is", "Mechanism", "Result"],
            "data": {
                "Perforin": {
                    "What it is": "Pore-forming protein in cytolytic granules",
                    "Mechanism": "Creates pores in the target cell membrane",
                    "Result": "Lets granzymes enter the target cell"
                },
                "Granzyme": {
                    "What it is": "Protease stored in cytolytic granules",
                    "Mechanism": "Cleaves and activates caspases",
                    "Result": "Induces apoptosis of the target cell"
                },
                "FasL": {
                    "What it is": "Death ligand on the NK-cell surface",
                    "Mechanism": "Binds Fas on the target cell",
                    "Result": "Triggers caspase signaling and apoptosis"
                },
                "CD16 (FcγRIII)": {
                    "What it is": "Antibody (Fc) receptor on NK cells",
                    "Mechanism": "Binds IgG coating an infected cell",
                    "Result": "Mediates antibody-dependent cytotoxicity"
                },
                "Type I interferon": {
                    "What it is": "Antiviral cytokine (IFN-alpha/beta)",
                    "Mechanism": "Activates NK cells together with IL-12",
                    "Result": "Boosts NK killing of infected cells"
                },
                "Low MHC class I": {
                    "What it is": "Loss of the self-signal on infected cells",
                    "Mechanism": "Removes the NK inhibitory signal",
                    "Result": "Licenses the NK cell to kill the target"
                }
            }
        },
        {
            "slug": "sirs_sepsis_spectrum",
            "title": "From Inflammation to Sepsis",
            "subtitle": "Match each stage of dysregulated inflammation to its definition, feature, and cause",
            "categories": ["Definition", "Key feature", "Trigger / cause"],
            "data": {
                "Cytokine storm": {
                    "Definition": "Positive feedback loop of inflammation",
                    "Key feature": "Causes vasodilation and capillary leakage",
                    "Trigger / cause": "High LPS and extensive TLR4 activation"
                },
                "SIRS": {
                    "Definition": "Systemic inflammatory response, two or more criteria",
                    "Key feature": "Abnormal temperature, heart rate, respiratory rate, or WBC count",
                    "Trigger / cause": "Infection or sterile injury such as trauma or pancreatitis"
                },
                "Sepsis": {
                    "Definition": "SIRS plus a documented infection",
                    "Key feature": "Infection-driven systemic inflammation",
                    "Trigger / cause": "A confirmed source of infection"
                },
                "Septic shock": {
                    "Definition": "Sepsis with persistent hypotension",
                    "Key feature": "Hypotension despite intravenous fluids",
                    "Trigger / cause": "Cytokine-induced systemic vasodilation"
                },
                "MODS": {
                    "Definition": "Multi-organ dysfunction syndrome",
                    "Key feature": "Damage to multiple organ systems",
                    "Trigger / cause": "Progression beyond septic shock; mortality over 50%"
                }
            }
        }
    ]
}
