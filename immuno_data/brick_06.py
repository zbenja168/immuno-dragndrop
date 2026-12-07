BRICK = {
    "brick_num": 6,
    "brick_title": "Major Histocompatibility Complex",
    "games": [
        {
            "slug": "mhc_structure",
            "title": "Building the MHC Molecules",
            "subtitle": "Match each structural component to its molecule, role, and peptide fact",
            "categories": ["Molecule it builds", "Structural role", "Peptide / gene fact"],
            "data": {
                "MHC class I alpha chain": {
                    "Molecule it builds": "The heavy chain of MHC class I",
                    "Structural role": "Membrane-spanning chain with alpha1, alpha2, alpha3 domains",
                    "Peptide / gene fact": "Its alpha1 and alpha2 domains form the class I groove"
                },
                "Beta-2-microglobulin": {
                    "Molecule it builds": "The second subunit of MHC class I",
                    "Structural role": "Non-covalently associated light chain, no membrane anchor",
                    "Peptide / gene fact": "Encoded on chromosome 15, outside the MHC region"
                },
                "MHC class II alpha and beta chains": {
                    "Molecule it builds": "The two chains of MHC class II",
                    "Structural role": "Two membrane-spanning chains, each with two domains",
                    "Peptide / gene fact": "Their alpha1 and beta1 domains form the class II groove"
                },
                "Class I peptide-binding groove": {
                    "Molecule it builds": "The cleft of the class I molecule",
                    "Structural role": "Built from a single chain (alpha1 plus alpha2)",
                    "Peptide / gene fact": "Holds short peptides, 8 to 11 amino acids long"
                },
                "Class II peptide-binding groove": {
                    "Molecule it builds": "The cleft of the class II molecule",
                    "Structural role": "Built from two chains (alpha1 plus beta1)",
                    "Peptide / gene fact": "Holds longer peptides, roughly 10 to 30 amino acids"
                }
            }
        },
        {
            "slug": "peptide_loading",
            "title": "Peptide-Loading Machinery",
            "subtitle": "Match each protein to its loading pathway, action, and location",
            "categories": ["Loading step", "Key action", "Compartment"],
            "data": {
                "Proteasome": {
                    "Loading step": "Generates peptides for MHC class I",
                    "Key action": "Digests ubiquitin-tagged endogenous proteins",
                    "Compartment": "Cytosol"
                },
                "TAP transporter": {
                    "Loading step": "Peptide transport for MHC class I",
                    "Key action": "Moves 8 to 16 amino acid peptides into the ER",
                    "Compartment": "ER membrane"
                },
                "Tapasin": {
                    "Loading step": "MHC class I loading",
                    "Key action": "Tethers MHC class I close to TAP for loading",
                    "Compartment": "ER lumen"
                },
                "Invariant chain (CLIP)": {
                    "Loading step": "Groove protection for MHC class II",
                    "Key action": "Blocks the class II groove until it reaches the endosome",
                    "Compartment": "ER, then endosome"
                },
                "HLA-DM": {
                    "Loading step": "Peptide exchange for MHC class II",
                    "Key action": "Swaps CLIP for an antigenic peptide",
                    "Compartment": "Acidic endosome"
                }
            }
        },
        {
            "slug": "mhc_cells",
            "images": {"Erythrocyte": "pic_img/fig-immuno-03-04-b.jpg", "Dendritic cell": "pic_img/fig-immuno-03-07.jpg", "Natural killer cell": "pic_img/fig-immuno-01-04-e.jpg"},
            "title": "Cells in MHC-Restricted Immunity",
            "subtitle": "Match each cell to its MHC link, main action, and key detail",
            "categories": ["MHC / co-receptor link", "Main action", "Key detail"],
            "data": {
                "CD8 cytotoxic T cell": {
                    "MHC / co-receptor link": "Reads peptide on MHC class I via CD8",
                    "Main action": "Kills infected or tumor cells with perforin and granzymes",
                    "Key detail": "Induces apoptosis in the target cell"
                },
                "CD4 helper T cell": {
                    "MHC / co-receptor link": "Reads peptide on MHC class II via CD4",
                    "Main action": "Secretes cytokines to activate other leukocytes",
                    "Key detail": "Promotes antibody production by B cells"
                },
                "Erythrocyte": {
                    "MHC / co-receptor link": "Lacks a nucleus, so expresses no MHC class I",
                    "Main action": "Cannot be flagged as infected to CD8 T cells",
                    "Key detail": "Lets the malaria parasite hide inside red cells"
                },
                "Dendritic cell": {
                    "MHC / co-receptor link": "Professional APC rich in MHC class II",
                    "Main action": "Cross-presents viral antigen on both MHC I and II",
                    "Key detail": "Can activate both CD4 and CD8 T cells"
                },
                "Natural killer cell": {
                    "MHC / co-receptor link": "Inhibited by MHC class I on healthy cells",
                    "Main action": "Kills cells that have lost MHC class I",
                    "Key detail": "Counters viruses like CMV that block TAP"
                }
            }
        },
        {
            "slug": "mhc_genetics",
            "title": "MHC Genetics and Inheritance",
            "subtitle": "Match each genetic concept to its meaning, consequence, and example",
            "categories": ["What it means", "Consequence", "Example / number"],
            "data": {
                "Polymorphism": {
                    "What it means": "Many alleles exist in the population for each gene",
                    "Consequence": "MHC is the most polymorphic gene set in humans",
                    "Example / number": "Over 15,000 alleles; about 1 in 500,000 share yours"
                },
                "Codominant expression": {
                    "What it means": "Alleles from both parents are expressed together",
                    "Consequence": "A cell displays 6 class I and 6 class II molecules",
                    "Example / number": "Both maternal and paternal HLA-A appear on the surface"
                },
                "Haplotype": {
                    "What it means": "MHC alleles inherited together on one chromosome 6",
                    "Consequence": "You inherit one haplotype from each parent",
                    "Example / number": "Two haplotypes give two copies of each gene"
                },
                "HLA nomenclature": {
                    "What it means": "Naming with an asterisk and colon-separated numbers",
                    "Consequence": "Separates major groups from fine sequence variants",
                    "Example / number": "HLA-A*01:01 versus HLA-A*01:37"
                },
                "Transplant matching": {
                    "What it means": "Donor and recipient MHC compared for similarity",
                    "Consequence": "A closer match means slower, milder rejection",
                    "Example / number": "Self MHC is tolerated; foreign MHC triggers rejection"
                }
            }
        }
    ]
}
