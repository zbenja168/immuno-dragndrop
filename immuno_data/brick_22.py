BRICK = {
    "brick_num": 22,
    "brick_title": "Tumors and Transplants",
    "games": [
        {
            "slug": "tumor_antigen_types",
            "title": "Types of Tumor Antigens",
            "subtitle": "Match each category of tumor antigen to its origin, example, and key fact",
            "categories": ["Origin", "Classic Example", "Key Fact"],
            "data": {
                "Neoantigens": {
                    "Origin": "Mutated self-proteins differing substantially from normal",
                    "Classic Example": "Accumulated genetic mutations create brand-new antigens",
                    "Key Fact": "Presented on MHC class I and recognized by CTLs"
                },
                "Oncogene Products": {
                    "Origin": "Mutated proto-oncogenes that now cause cancer",
                    "Classic Example": "Proto-oncogene that once regulated normal cell division",
                    "Key Fact": "Generate tumor-associated neoantigens"
                },
                "Aberrantly-Expressed Self-Protein": {
                    "Origin": "Normal self-protein expressed abnormally by tumor cells",
                    "Classic Example": "Telomerase, expressed in the vast majority of cancers",
                    "Key Fact": "Halts the telomere shortening seen in senescence"
                },
                "Oncogenic Viral Proteins": {
                    "Origin": "Proteins made by a cancer-causing virus",
                    "Classic Example": "HPV proteins that interact with p53",
                    "Key Fact": "Help prevent apoptosis of cancer cells"
                }
            }
        },
        {
            "slug": "tumor_evasion_strategies",
            "title": "Tumor Immune Evasion Strategies",
            "subtitle": "Match each evasion strategy to its mechanism, key players, and effect",
            "categories": ["Mechanism", "Key Players", "Effect"],
            "data": {
                "Low Immunogenicity": {
                    "Mechanism": "Downregulate surface molecules needed for detection",
                    "Key Players": "Class I MHC, adhesion, and co-stimulatory molecules",
                    "Effect": "Tumor antigens are no longer presented or detected"
                },
                "Tolerance": {
                    "Mechanism": "Present self-peptide without co-stimulation",
                    "Key Players": "Absent co-stimulatory molecules",
                    "Effect": "Induces T cell peripheral tolerance"
                },
                "Antigenic Modulation": {
                    "Mechanism": "Select for cells lacking the targeted antigen",
                    "Key Players": "Antibodies mediating ADCC",
                    "Effect": "Antigen-presenting cancer cells are eliminated, others survive"
                },
                "Immune Suppression": {
                    "Mechanism": "Secrete suppressive cytokines into the microenvironment",
                    "Key Players": "TGF-beta and IL-10",
                    "Effect": "Suppresses Th1 and M1 cells, induces Tregs and M2s"
                },
                "Immune Privilege": {
                    "Mechanism": "Physically block and inactivate immune cells",
                    "Key Players": "Extracellular matrix components and PD-L1",
                    "Effect": "Excludes immune cells and inactivates those that infiltrate"
                }
            }
        },
        {
            "slug": "graft_types",
            "title": "Graft Types by Donor and Recipient",
            "subtitle": "Match each graft to its donor-recipient relationship, prefix, and example",
            "categories": ["Donor-Recipient Relationship", "Prefix Meaning", "Example"],
            "data": {
                "Autograft": {
                    "Donor-Recipient Relationship": "Same individual, self to self",
                    "Prefix Meaning": "'auto' = self",
                    "Example": "Skin taken from the thigh to a burn on the chest"
                },
                "Isograft": {
                    "Donor-Recipient Relationship": "Between genetically identical individuals",
                    "Prefix Meaning": "'iso' = identical",
                    "Example": "A graft exchanged between identical twins"
                },
                "Allograft": {
                    "Donor-Recipient Relationship": "Between genetically different people of the same species",
                    "Prefix Meaning": "'allo' = another",
                    "Example": "Most human-to-human transplants in the United States"
                },
                "Xenograft": {
                    "Donor-Recipient Relationship": "Between different species",
                    "Prefix Meaning": "'xeno' = foreign",
                    "Example": "Pig heart valves placed into a human"
                }
            }
        },
        {
            "slug": "transplant_rejection_timing",
            "title": "Rejection and GVHD by Timing",
            "subtitle": "Match each transplant reaction to its timing, mediators, and hallmark pathology",
            "categories": ["Timing", "Primary Mediators", "Hallmark Pathology"],
            "data": {
                "Hyperacute Rejection": {
                    "Timing": "Minutes to 24 hours after transplant",
                    "Primary Mediators": "Preformed recipient antibodies and complement",
                    "Hallmark Pathology": "Thrombosis with ischemia and necrosis of the graft"
                },
                "Acute Rejection": {
                    "Timing": "One week to several months after transplant",
                    "Primary Mediators": "Recipient CTLs, Th1 cytokines, and alloantibodies",
                    "Hallmark Pathology": "Vasculitis with dense interstitial lymphocyte infiltrate"
                },
                "Chronic Rejection": {
                    "Timing": "Months to years after transplant",
                    "Primary Mediators": "Recipient helper T cells and their cytokines",
                    "Hallmark Pathology": "Arteriosclerosis compromising graft blood flow"
                },
                "Graft-Versus-Host Disease": {
                    "Timing": "Weeks to years, as donor cells attack the host",
                    "Primary Mediators": "Donor CTLs and NK cells targeting recipient tissue",
                    "Hallmark Pathology": "Rash, jaundice, and diarrhea (skin, liver, GI tract)"
                }
            }
        }
    ]
}
