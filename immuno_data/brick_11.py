BRICK = {
    "brick_num": 11,
    "brick_title": "Immunologic Tolerance",
    "games": [
        {
            "slug": "checkpoint_costim_molecules",
            "title": "Costimulatory & Checkpoint Molecules",
            "subtitle": "Match each tolerance-related surface molecule to its cell, class, and effect",
            "categories": ["Cell that expresses it", "Class of molecule", "Effect on the immune response"],
            "data": {
                "CD28": {
                    "Cell that expresses it": "Naive T cells",
                    "Class of molecule": "Costimulatory receptor",
                    "Effect on the immune response": "Delivers signal 2 that primes the T cell"
                },
                "CTLA-4": {
                    "Cell that expresses it": "Regulatory T cells",
                    "Class of molecule": "Competitive inhibitory receptor",
                    "Effect on the immune response": "Blocks costimulation by grabbing B7 away from CD28"
                },
                "PD-1": {
                    "Cell that expresses it": "Activated T cells",
                    "Class of molecule": "Checkpoint receptor",
                    "Effect on the immune response": "Turns off the activation signal via PD-L1/PD-L2"
                },
                "Fas (CD95)": {
                    "Cell that expresses it": "Widely expressed, including T cells",
                    "Class of molecule": "Death receptor",
                    "Effect on the immune response": "Triggers apoptosis when bound by FasL"
                },
                "FcgammaRIIB": {
                    "Cell that expresses it": "B cells",
                    "Class of molecule": "Fc receptor for IgG",
                    "Effect on the immune response": "Downregulates antibody production and promotes apoptosis"
                }
            }
        },
        {
            "slug": "treg_suppression_mechanisms",
            "title": "How Regulatory T Cells Suppress",
            "subtitle": "Match each Treg suppressive mechanism to its mediator and outcome",
            "categories": ["Molecule or mediator", "How it acts", "Result"],
            "data": {
                "IL-2 sequestration": {
                    "Molecule or mediator": "High-affinity IL-2 receptor (CD25)",
                    "How it acts": "Soaks up available local IL-2",
                    "Result": "Deprives effector T cells of a growth signal"
                },
                "Cytokine secretion": {
                    "Molecule or mediator": "IL-10 and TGF-beta",
                    "How it acts": "Releases anti-inflammatory cytokines",
                    "Result": "Attenuates the overall immune response"
                },
                "Costimulation blockade": {
                    "Molecule or mediator": "CTLA-4",
                    "How it acts": "Blocks B7-CD28 binding",
                    "Result": "Prevents costimulation of other T cells"
                },
                "Cytotoxic killing": {
                    "Molecule or mediator": "Perforin and granzymes",
                    "How it acts": "Directly lyses the target cell",
                    "Result": "Kills autoreactive T cells"
                }
            }
        },
        {
            "slug": "gut_oral_tolerance_players",
            "images": {"Goblet cell": "pic_img/papic-195.jpg"},
            "title": "The Gut Immune System & Oral Tolerance",
            "subtitle": "Match each intestinal cell to its product, action, and role in tolerance",
            "categories": ["Main product or cargo", "Action", "Contribution to tolerance"],
            "data": {
                "Goblet cell": {
                    "Main product or cargo": "Mucus",
                    "Action": "Secreted to coat the epithelium",
                    "Contribution to tolerance": "Traps pathogens before they reach enterocytes"
                },
                "Paneth cell": {
                    "Main product or cargo": "Defensins",
                    "Action": "Releases antimicrobial peptides",
                    "Contribution to tolerance": "Limits bacteria crossing the epithelial layer"
                },
                "Plasma cell (resident B cell)": {
                    "Main product or cargo": "IgA",
                    "Action": "Secreted into the gut lumen",
                    "Contribution to tolerance": "Neutralizes pathogens in the lumen"
                },
                "M cell": {
                    "Main product or cargo": "Sampled luminal antigen",
                    "Action": "Transports antigen into Peyer's patches",
                    "Contribution to tolerance": "Delivers antigen for immune sampling"
                },
                "Tolerogenic dendritic cell": {
                    "Main product or cargo": "Retinoic acid and TGF-beta",
                    "Action": "Presents antigen without inflammation",
                    "Contribution to tolerance": "Drives T cells to become induced Tregs (iTregs)"
                }
            }
        },
        {
            "slug": "broken_tolerance_clinical",
            "title": "When Tolerance Breaks Down",
            "subtitle": "Match each clinical scenario to its defect, consequence, and clue",
            "categories": ["Underlying defect", "Immunologic consequence", "Key clinical clue"],
            "data": {
                "IPEX syndrome": {
                    "Underlying defect": "Loss-of-function mutation in FOXP3",
                    "Immunologic consequence": "No functional regulatory T cells",
                    "Key clinical clue": "X-linked autoimmune enteropathy and endocrinopathy in infancy"
                },
                "ALPS": {
                    "Underlying defect": "Defective Fas-mediated apoptosis",
                    "Immunologic consequence": "Autoreactive lymphocytes accumulate",
                    "Key clinical clue": "Splenomegaly, hepatomegaly, lymphadenopathy, cytopenias"
                },
                "Tumor immune evasion": {
                    "Underlying defect": "Tumor PD-L1 expression and Treg recruitment",
                    "Immunologic consequence": "Suppressed anti-tumor T-cell response",
                    "Key clinical clue": "Stable tumors found rich in regulatory T cells"
                },
                "Peanut allergy before therapy": {
                    "Underlying defect": "Th2/IgE-dominated response to a food antigen",
                    "Immunologic consequence": "Failure of oral tolerance",
                    "Key clinical clue": "Anaphylaxis to trace peanut exposure"
                }
            }
        }
    ]
}
