BRICK = {
    "brick_num": 7,
    "brick_title": "Antigen Receptor Generation and Structure",
    "games": [
        {
            "slug": "antibody_isotypes",
            "images": {"IgM": "pic_img/fig-immuno-07-07.jpg"},
            "title": "The Five Antibody Isotypes",
            "subtitle": "Match each immunoglobulin class to its form, role, and signature fact",
            "categories": ["Structural Form", "Primary Role", "Signature Fact"],
            "data": {
                "IgM": {
                    "Structural Form": "Pentamer held together by a J chain",
                    "Primary Role": "First antibody made; strong complement activator",
                    "Signature Fact": "Highest avidity of all the isotypes"
                },
                "IgG": {
                    "Structural Form": "Monomer; most abundant serum antibody",
                    "Primary Role": "Opsonization, complement fixation, and ADCC",
                    "Signature Fact": "Only class that crosses the placenta (via FcRn)"
                },
                "IgA": {
                    "Structural Form": "Dimer at mucosa, monomer in the blood",
                    "Primary Role": "Mucosal defense in tears, saliva, breast milk",
                    "Signature Fact": "Crosses epithelium via the poly-Ig receptor"
                },
                "IgE": {
                    "Structural Form": "Monomer bound to FcERI on cells",
                    "Primary Role": "Allergy and defense against helminths",
                    "Signature Fact": "Triggers mast cell and eosinophil degranulation"
                },
                "IgD": {
                    "Structural Form": "Monomer on the naive B cell surface",
                    "Primary Role": "Signaling during naive B cell activation",
                    "Signature Fact": "Secreted only at very low levels"
                }
            }
        },
        {
            "slug": "antibody_structure",
            "title": "Parts of an Antibody Molecule",
            "subtitle": "Place each region or chain of the Y-shaped BCR/Ig",
            "categories": ["What It Is", "Composition", "Function or Feature"],
            "data": {
                "Heavy chain": {
                    "What It Is": "One of the two large chains",
                    "Composition": "One variable domain plus 3-4 constant domains",
                    "Function or Feature": "Its constant region determines the isotype"
                },
                "Light chain": {
                    "What It Is": "One of the two small chains",
                    "Composition": "One variable domain plus one constant domain",
                    "Function or Feature": "Comes as either kappa or lambda type"
                },
                "Fab region": {
                    "What It Is": "The two arms of the Y",
                    "Composition": "Variable domains plus the first constant domains",
                    "Function or Feature": "Antigen-binding fragment; contacts the epitope"
                },
                "Fc region": {
                    "What It Is": "The stem or base of the Y",
                    "Composition": "Paired heavy-chain constant domains",
                    "Function or Feature": "Effector functions via complement and Fc receptors"
                },
                "Hinge region": {
                    "What It Is": "Flexible segment between the arms",
                    "Composition": "The point where the two heavy chains join",
                    "Function or Feature": "Lets the molecule twist and bend"
                }
            }
        },
        {
            "slug": "generation_molecules",
            "title": "Molecules of Antigen Receptor Generation",
            "subtitle": "Match each molecule to its identity, role, and related concept",
            "categories": ["Type or Location", "Role", "Related Concept"],
            "data": {
                "RAG-1 / RAG-2": {
                    "Type or Location": "Recombinase enzyme in developing lymphocytes",
                    "Role": "Cuts DNA so V, D, and J segments can be joined",
                    "Related Concept": "Deficiency causes SCID (loss of B and T cells)"
                },
                "TdT": {
                    "Type or Location": "Enzyme acting at the segment junctions",
                    "Role": "Adds random nucleotides between joined segments",
                    "Related Concept": "Source of junctional diversity"
                },
                "J chain": {
                    "Type or Location": "Small joining polypeptide",
                    "Role": "Links the subunits of pentameric IgM and dimeric IgA",
                    "Related Concept": "Needed to build multimeric antibodies"
                },
                "Poly-Ig receptor": {
                    "Type or Location": "Receptor on mucosal epithelial cells",
                    "Role": "Transcytoses IgA across the epithelium",
                    "Related Concept": "Delivers IgA into mucosal secretions"
                },
                "FcRn": {
                    "Type or Location": "Neonatal Fc receptor for IgG",
                    "Role": "Mediates placental transfer and extends IgG half-life",
                    "Related Concept": "Explains IgG's long circulation and maternal transfer"
                },
                "CDR3": {
                    "Type or Location": "Hypervariable loop of the variable domain",
                    "Role": "Contacts antigen and is the most diverse region",
                    "Related Concept": "Encoded by the junctions, not the germline"
                }
            }
        },
        {
            "slug": "b_cell_activation",
            "title": "B Cell Activation and Maturation",
            "subtitle": "Order the events that shape a B cell after it meets antigen",
            "categories": ["Description", "Requirement or Timing", "Result"],
            "data": {
                "Naive B cell": {
                    "Description": "Mature B cell that has not met its antigen",
                    "Requirement or Timing": "Before antigen encounter; recirculates through SLOs",
                    "Result": "Surface expresses both IgM and IgD"
                },
                "Clonal selection": {
                    "Description": "Antigen-specific B cells are picked to proliferate",
                    "Requirement or Timing": "Cognate antigen binding inside a lymphoid organ",
                    "Result": "Identical daughter clones sharing one idiotype"
                },
                "Somatic hypermutation": {
                    "Description": "Random point mutations in variable-domain genes",
                    "Requirement or Timing": "After antigen encounter, in activated B cells",
                    "Result": "Mutations cluster in the CDRs (hypervariable regions)"
                },
                "Affinity maturation": {
                    "Description": "Selection favoring the best antigen-binding B cells",
                    "Requirement or Timing": "Competition for limited antigen; weak binders die",
                    "Result": "Average affinity of the repertoire increases"
                },
                "Isotype switching": {
                    "Description": "Change of the heavy-chain constant region only",
                    "Requirement or Timing": "Needs CD4+ helper T cell signals",
                    "Result": "New class (e.g., IgM to IgG) with the same specificity"
                }
            }
        }
    ]
}
