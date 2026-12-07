BRICK = {
    "brick_num": 3,
    "brick_title": "Phagocyte Function",
    "games": [
        {
            "slug": "identifying_phagocytes",
            "images": {"Neutrophil": "pic_img/impic-099.jpg", "Monocyte": "pic_img/fig-immuno-03-04.jpg", "Macrophage": "pic_img/fig-immuno-01-04.jpg", "Dendritic cell": "pic_img/fig-immuno-03-07.jpg"},
            "title": "Identifying the Phagocytes",
            "subtitle": "Match each phagocyte to its location, appearance, and signature job",
            "categories": ["Location", "Nucleus / Shape", "Signature Function"],
            "data": {
                "Neutrophil": {
                    "Location": "Blood, then first cell into infected tissue",
                    "Nucleus / Shape": "Multilobed, segmented nucleus with granules",
                    "Signature Function": "Rapid phagocytic killing and NETosis"
                },
                "Monocyte": {
                    "Location": "Circulates in the bloodstream",
                    "Nucleus / Shape": "Large horseshoe / kidney-shaped nucleus",
                    "Signature Function": "Precursor to tissue macrophages and dendritic cells"
                },
                "Macrophage": {
                    "Location": "Resident within tissues (e.g., liver, brain)",
                    "Nucleus / Shape": "Large cell with small round nucleus",
                    "Signature Function": "Long-term surveillance and tissue repair"
                },
                "Dendritic cell": {
                    "Location": "Tissue, then migrates to lymph nodes",
                    "Nucleus / Shape": "Star-shaped with dendrite-like projections",
                    "Signature Function": "Prime naive T cells in lymphoid organs"
                }
            }
        },
        {
            "slug": "killing_mechanisms",
            "title": "Phagocyte Killing Mechanisms",
            "subtitle": "Match each antimicrobial weapon to its key molecule and action",
            "categories": ["Key Molecule / Enzyme", "Product", "Action"],
            "data": {
                "Reactive oxygen species": {
                    "Key Molecule / Enzyme": "NADPH oxidase, then superoxide dismutase and myeloperoxidase",
                    "Product": "Superoxide, hydrogen peroxide, hypochlorous acid",
                    "Action": "Respiratory burst damages microbial DNA and lipids"
                },
                "Reactive nitrogen species": {
                    "Key Molecule / Enzyme": "Inducible nitric oxide synthase (iNOS)",
                    "Product": "Nitric oxide and peroxynitrite",
                    "Action": "Toxic radicals made from arginine, leaving citrulline"
                },
                "Lysozyme": {
                    "Key Molecule / Enzyme": "Lysozyme enzyme",
                    "Product": "Degraded peptidoglycan fragments",
                    "Action": "Breaks down the bacterial cell wall peptidoglycan"
                },
                "Defensins": {
                    "Key Molecule / Enzyme": "Defensin antimicrobial peptides",
                    "Product": "Pores in the microbial membrane",
                    "Action": "Punch holes in bacterial cell membranes"
                },
                "Lactoferrin": {
                    "Key Molecule / Enzyme": "Lactoferrin protein",
                    "Product": "An iron-depleted environment",
                    "Action": "Sequesters iron that bacteria need to grow"
                }
            }
        },
        {
            "slug": "cytokines_and_mediators",
            "title": "Cytokines and Inflammatory Mediators",
            "subtitle": "Match each mediator to its class, source, and function",
            "categories": ["Class", "Main Source", "Function"],
            "data": {
                "C-reactive protein (CRP)": {
                    "Class": "Acute phase protein",
                    "Main Source": "Liver, in response to IL-1, IL-6, TNF-alpha",
                    "Function": "Opsonin and marker of general inflammation"
                },
                "IL-8 (CXCL8)": {
                    "Class": "Chemokine",
                    "Main Source": "Neutrophils and other leukocytes",
                    "Function": "Recruits neutrophils to the site of inflammation"
                },
                "GM-CSF": {
                    "Class": "Colony-stimulating factor",
                    "Main Source": "Neutrophils, signaling to the bone marrow",
                    "Function": "Drives production of granulocytes and monocytes"
                },
                "Prostaglandins": {
                    "Class": "Lipid mediator from arachidonic acid",
                    "Main Source": "Almost all cells, induced by proinflammatory cytokines",
                    "Function": "Act on the hypothalamus to induce fever"
                },
                "IFN-gamma": {
                    "Class": "Activating cytokine",
                    "Main Source": "NK cells and M1 macrophages",
                    "Function": "Activates M1 macrophages to kill intracellular microbes"
                }
            }
        },
        {
            "slug": "tissue_resident_macrophages",
            "images": {"Alveolar macrophage": "pic_img/fig-immuno-03-05.jpg"},
            "title": "Tissue-Resident Macrophages",
            "subtitle": "Match each resident macrophage to where it lives and what it does",
            "categories": ["Resides In", "Primary Local Job", "Distinctive Note"],
            "data": {
                "Kupffer cell": {
                    "Resides In": "Liver sinusoids",
                    "Primary Local Job": "Filters pathogens from the blood",
                    "Distinctive Note": "Named resident macrophage of the liver"
                },
                "Microglia": {
                    "Resides In": "Brain and central nervous system",
                    "Primary Local Job": "Immune surveillance of neural tissue",
                    "Distinctive Note": "The brain's dedicated macrophage population"
                },
                "Alveolar macrophage": {
                    "Resides In": "Lung alveoli",
                    "Primary Local Job": "Clears inhaled debris and microbes",
                    "Distinctive Note": "Helps maintain pulmonary surfactant levels"
                },
                "Bone macrophage": {
                    "Resides In": "Bone",
                    "Primary Local Job": "Carries out bone remodeling",
                    "Distinctive Note": "Reshapes the bony matrix over time"
                }
            }
        }
    ]
}
