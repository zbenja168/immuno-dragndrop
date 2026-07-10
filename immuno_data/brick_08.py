BRICK = {
    "brick_num": 8,
    "brick_title": "B Cell Development and Activation",
    "games": [
        {
            "slug": "b_cell_maturation_stages",
            "title": "Stages of B Cell Maturation",
            "subtitle": "Match each bone-marrow maturation stage to its defining features",
            "categories": ["Defining Event", "Receptor Expressed", "Key Feature"],
            "data": {
                "Pro-B cell": {
                    "Defining Event": "Heavy chain VDJ recombination begins",
                    "Receptor Expressed": "No complete receptor yet",
                    "Key Feature": "Earliest committed stage in the bone marrow"
                },
                "Pre-B cell": {
                    "Defining Event": "VH domain complete; light chain VJ begins",
                    "Receptor Expressed": "Pre-BCR: mu heavy chain plus surrogate light chain",
                    "Key Feature": "Allelic exclusion is tested here"
                },
                "Immature B cell": {
                    "Defining Event": "Rearranged light chain forms a complete BCR",
                    "Receptor Expressed": "Surface IgM only",
                    "Key Feature": "Negative selection and receptor editing occur"
                },
                "Mature naive B cell": {
                    "Defining Event": "Released into circulation toward the SLOs",
                    "Receptor Expressed": "Surface IgM and IgD",
                    "Key Feature": "Expresses both mu and delta constant domains"
                }
            }
        },
        {
            "slug": "secondary_lymphoid_architecture",
            "title": "Architecture of the Secondary Lymphoid Organs",
            "subtitle": "Place each region of the lymph node or spleen with its residents and role",
            "categories": ["Location", "Predominant Cells", "Function"],
            "data": {
                "Lymph node cortex": {
                    "Location": "Outer lymph node, contains follicles",
                    "Predominant Cells": "Quiescent B cells; germinal centers when active",
                    "Function": "Affinity maturation and isotype switching"
                },
                "Lymph node paracortex": {
                    "Location": "Deep lymph node, below the cortex",
                    "Predominant Cells": "T cells and dendritic cells",
                    "Function": "Houses high endothelial venules for lymphocyte entry"
                },
                "Splenic PALS": {
                    "Location": "White pulp around the central arteriole",
                    "Predominant Cells": "T cells",
                    "Function": "Periarteriolar lymphoid sheath, the splenic T cell zone"
                },
                "Splenic marginal zone": {
                    "Location": "Border between red and white pulp",
                    "Predominant Cells": "Marginal-zone B cells, B1 cells, macrophages",
                    "Function": "Captures blood-borne antigens; low activation threshold"
                },
                "Splenic red pulp": {
                    "Location": "Bulk of spleen, open circulatory system",
                    "Predominant Cells": "Most of the lymphocytes",
                    "Function": "Filters the blood"
                }
            }
        },
        {
            "slug": "b_cell_activation_pathways",
            "title": "Pathways of B Cell Activation",
            "subtitle": "Match each activation scenario to its mechanism and antibody outcome",
            "categories": ["Antigen / Setup", "Mechanism", "Antibody Response"],
            "data": {
                "T-dependent activation": {
                    "Antigen / Setup": "Protein antigen",
                    "Mechanism": "BCR internalizes antigen, presents on MHC II to Tfh; CD40-CD40L",
                    "Antibody Response": "Class-switched, high-affinity IgG plus memory"
                },
                "T-independent activation": {
                    "Antigen / Setup": "Multivalent polysaccharide antigen",
                    "Mechanism": "BCR crosslinking plus PRR or CR2-C3d, no T cell help",
                    "Antibody Response": "Low-affinity IgM, no germinal center"
                },
                "Conjugate vaccine": {
                    "Antigen / Setup": "Polysaccharide covalently linked to a peptide",
                    "Mechanism": "Anti-polysaccharide BCR presents the peptide to a T cell",
                    "Antibody Response": "High-affinity, polysaccharide-specific IgG"
                },
                "B1 / marginal-zone B cells": {
                    "Antigen / Setup": "Blood-borne antigens in the marginal zone",
                    "Mechanism": "Low activation threshold, do not receive T cell help",
                    "Antibody Response": "Predominantly IgM"
                }
            }
        },
        {
            "slug": "germinal_center_reaction",
            "title": "Inside the Germinal Center",
            "subtitle": "Match each germinal center player or zone to its process and result",
            "categories": ["Where / Trigger", "Process", "Result"],
            "data": {
                "Dark zone": {
                    "Where / Trigger": "Darker-staining region of the germinal center",
                    "Process": "Rapid B cell proliferation and somatic hypermutation",
                    "Result": "Mutations introduced into CDR / hypervariable regions"
                },
                "Light zone": {
                    "Where / Trigger": "Lighter-staining region of the germinal center",
                    "Process": "Antigen held on FDCs tests BCR affinity",
                    "Result": "High-affinity clones survive, low-affinity ones apoptose"
                },
                "Activation-induced deaminase (AID)": {
                    "Where / Trigger": "Enzyme expressed by light-zone B cells",
                    "Process": "Deletes DNA between constant-region genes",
                    "Result": "Switches mu/delta to gamma, alpha, or epsilon"
                },
                "Follicular helper T cell (Tfh)": {
                    "Where / Trigger": "CD40L and cytokines delivered in the light zone",
                    "Process": "Provides CD40 signal and cytokine help",
                    "Result": "Directs class switch: IFN-gamma to IgG, IL-4 to IgE, TGF-beta to IgA"
                }
            }
        }
    ]
}
