BRICK = {
    "brick_num": 5,
    "brick_title": "Inborn Errors of Innate Immunity",
    "games": [
        {
            "slug": "leukocyte_recruitment_molecules",
            "title": "Molecules of Leukocyte Recruitment",
            "subtitle": "Match each molecule of neutrophil extravasation to its class, partner, and role",
            "categories": ["Molecule Class", "Binding Partner", "Role in Recruitment"],
            "data": {
                "Selectins (E- and P-selectin)": {
                    "Molecule Class": "Endothelial adhesion lectin",
                    "Binding Partner": "Sialyl-Lewis X on neutrophils",
                    "Role in Recruitment": "Low-affinity binding that starts slow rolling"
                },
                "Sialyl-Lewis X (sLeX)": {
                    "Molecule Class": "Neutrophil carbohydrate ligand",
                    "Binding Partner": "E- and P-selectins",
                    "Role in Recruitment": "Bound by selectins to begin tethering"
                },
                "LFA-1": {
                    "Molecule Class": "Neutrophil integrin (CD18 + CD11a)",
                    "Binding Partner": "ICAM-1 on the endothelium",
                    "Role in Recruitment": "Firm adhesion that arrests rolling"
                },
                "ICAM-1": {
                    "Molecule Class": "Endothelial intercellular adhesion molecule",
                    "Binding Partner": "LFA-1 integrin",
                    "Role in Recruitment": "Anchors neutrophil; upregulated by TNF-alpha and IL-1"
                },
                "CXCL8 (IL-8)": {
                    "Molecule Class": "Chemokine",
                    "Binding Partner": "Chemokine receptors on neutrophils",
                    "Role in Recruitment": "Upregulates integrins and forms a chemotactic gradient"
                },
                "PECAM-1": {
                    "Molecule Class": "Junctional adhesion molecule",
                    "Binding Partner": "PECAM-1 (homophilic binding)",
                    "Role in Recruitment": "Guides diapedesis across the endothelium"
                }
            }
        },
        {
            "slug": "chediak_higashi_features",
            "images": {"Skin, hair, and eyes": "pic_img/fig-immuno-05-05.jpg", "Peripheral blood smear": "pic_img/fig-immuno-05-06.jpg"},
            "title": "Chediak-Higashi Syndrome: System by System",
            "subtitle": "Match each affected system to its manifestation, cause, and key association",
            "categories": ["Manifestation", "Underlying Cause", "Key Association"],
            "data": {
                "Phagocytes and lymphocytes": {
                    "Manifestation": "Recurrent pyogenic and viral infections",
                    "Underlying Cause": "Defective lysosomes in neutrophils, CTLs, and NK cells",
                    "Key Association": "Staphylococcus aureus is the most common organism"
                },
                "Skin, hair, and eyes": {
                    "Manifestation": "Partial oculocutaneous albinism",
                    "Underlying Cause": "Giant melanosomes not transferred to keratinocytes",
                    "Key Association": "Silver, gray, or light-blond hair"
                },
                "Platelets": {
                    "Manifestation": "Easy bruising and prolonged bleeding",
                    "Underlying Cause": "Defective platelet granules",
                    "Key Association": "Granules normally promote clotting"
                },
                "Nervous system": {
                    "Manifestation": "Peripheral neuropathy, ataxia, and cognitive decline",
                    "Underlying Cause": "Impaired vesicle trafficking in neurons",
                    "Key Association": "Worsens even after a successful HSCT"
                },
                "Peripheral blood smear": {
                    "Manifestation": "Giant inclusion bodies within granulocytes",
                    "Underlying Cause": "Failure of lysosome release and fusion",
                    "Key Association": "Large azurophilic granules confirm the diagnosis"
                },
                "Late immune dysregulation": {
                    "Manifestation": "Hemophagocytic lymphohistiocytosis (HLH)",
                    "Underlying Cause": "Hyper-inflammatory histiocyte and lymphocyte organ invasion",
                    "Key Association": "Causes pancytopenia; seen in over 80% without HSCT"
                }
            }
        },
        {
            "slug": "respiratory_burst_cgd",
            "title": "The Respiratory Burst and CGD",
            "subtitle": "Match each enzyme of oxygen-dependent killing to its reaction, product, and relevance",
            "categories": ["Reaction Catalyzed", "Product", "Relevance to CGD"],
            "data": {
                "NADPH oxidase": {
                    "Reaction Catalyzed": "Molecular oxygen to superoxide",
                    "Product": "Superoxide radical (O2-)",
                    "Relevance to CGD": "Defective enzyme; its loss disables the whole burst"
                },
                "Superoxide dismutase": {
                    "Reaction Catalyzed": "Superoxide to hydrogen peroxide",
                    "Product": "Hydrogen peroxide (H2O2)",
                    "Relevance to CGD": "Generates peroxide used in downstream killing"
                },
                "Myeloperoxidase": {
                    "Reaction Catalyzed": "Hydrogen peroxide to hypochlorite",
                    "Product": "Hypochlorite / bleach (HOCl)",
                    "Relevance to CGD": "Can salvage killing using bacterial H2O2"
                },
                "Bacterial catalase": {
                    "Reaction Catalyzed": "Hydrogen peroxide to water and oxygen",
                    "Product": "Water and oxygen",
                    "Relevance to CGD": "Lets catalase-positive microbes evade the burst"
                }
            }
        },
        {
            "slug": "lad1_clinical_clues",
            "images": {"Omphalitis with delayed cord separation": "pic_img/fig-immuno-05-03.jpg"},
            "title": "Leukocyte Adhesion Deficiency Type 1",
            "subtitle": "Match each clinical or lab clue of LAD-I to the reason it occurs",
            "categories": ["What Is Seen", "Reason It Occurs"],
            "data": {
                "Omphalitis with delayed cord separation": {
                    "What Is Seen": "Umbilical infection; cord detaches around day 30 instead of day 15",
                    "Reason It Occurs": "Neutrophils cannot migrate to the umbilical stump"
                },
                "Pus-free infections": {
                    "What Is Seen": "Red, warm skin and mucosal infections devoid of pus",
                    "Reason It Occurs": "Neutrophils cannot cross the vessel wall into tissue"
                },
                "Leukocytosis and neutrophilia": {
                    "What Is Seen": "Elevated circulating white blood cell and neutrophil counts",
                    "Reason It Occurs": "Neutrophils accumulate in the bloodstream, unable to extravasate"
                },
                "Poor healing and periodontitis": {
                    "What Is Seen": "Delayed wound healing and severe periodontal disease",
                    "Reason It Occurs": "Neutrophils are absent from tissue repair sites"
                },
                "Low CD18 on flow cytometry": {
                    "What Is Seen": "Reduced CD18 and CD11a expression on leukocytes",
                    "Reason It Occurs": "Mutated CD18 prevents LFA-1 from mediating firm adhesion"
                },
                "Treatment": {
                    "What Is Seen": "HSCT for severe disease; antibiotics and granulocyte transfusions for milder disease",
                    "Reason It Occurs": "Severe LAD-I is fatal before age 2 without transplant"
                }
            }
        }
    ]
}
