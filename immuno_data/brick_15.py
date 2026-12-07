BRICK = {
    "brick_num": 15,
    "brick_title": "Inborn Errors of Adaptive Immunity (2 of 2)",
    "games": [
        {
            "slug": "molecular_defects",
            "title": "Molecular Defect of Each IEI",
            "subtitle": "Match each inborn error of immunity to its gene, defect, and consequence",
            "categories": ["Mutated Gene / Protein", "Core Molecular Defect", "Key Immune Consequence"],
            "data": {
                "X-linked Hyper-IgM (X-HIMS)": {
                    "Mutated Gene / Protein": "CD40 ligand (CD40L) on T cells",
                    "Core Molecular Defect": "No CD40L-CD40 binding, so no class switching",
                    "Key Immune Consequence": "High IgM with low IgG, IgA, and IgE"
                },
                "Hyper-IgE Syndrome (HIES)": {
                    "Mutated Gene / Protein": "STAT3 transcription factor",
                    "Core Molecular Defect": "Naive T cells cannot differentiate into Th17",
                    "Key Immune Consequence": "Elevated IgE and cold abscesses"
                },
                "Wiskott-Aldrich Syndrome (WAS)": {
                    "Mutated Gene / Protein": "WAS protein (WASP)",
                    "Core Molecular Defect": "Impaired actin polymerization in blood cells",
                    "Key Immune Consequence": "Thrombocytopenia with small platelets"
                },
                "Mendelian Susceptibility to Mycobacteria (MSMD)": {
                    "Mutated Gene / Protein": "IL-12 receptor or IFN-gamma receptor",
                    "Core Molecular Defect": "Blocked Th1 response and macrophage activation",
                    "Key Immune Consequence": "Mycobacterial and intracellular infections"
                },
                "Common Variable Immunodeficiency (CVID)": {
                    "Mutated Gene / Protein": "ICOS/ICOSL or BAFF receptor (TACI)",
                    "Core Molecular Defect": "Defective plasma cell production",
                    "Key Immune Consequence": "Low IgG plus low IgA and/or IgM"
                }
            }
        },
        {
            "slug": "diagnosing_antibody_disorders",
            "title": "Diagnosing the Antibody Disorders",
            "subtitle": "Match each humoral IEI to its immunoglobulin pattern and workup",
            "categories": ["Immunoglobulin Pattern", "Other Key Lab Finding", "Confirmatory Test"],
            "data": {
                "Selective IgA Deficiency": {
                    "Immunoglobulin Pattern": "Low IgA with normal IgG, IgM, and IgE",
                    "Other Key Lab Finding": "Normal B and T cell numbers",
                    "Confirmatory Test": "Isolated low serum IgA level"
                },
                "CVID": {
                    "Immunoglobulin Pattern": "Low IgG plus low IgA and/or IgM",
                    "Other Key Lab Finding": "Reduced plasma cells; sometimes absent B cells",
                    "Confirmatory Test": "Exclude other causes, then gene sequencing"
                },
                "X-linked Hyper-IgM Syndrome": {
                    "Immunoglobulin Pattern": "High or normal IgM, low IgG, IgA, IgE",
                    "Other Key Lab Finding": "Neutropenia in about 65% of patients",
                    "Confirmatory Test": "Absent CD40L on activated T cells"
                },
                "Hyper-IgE Syndrome": {
                    "Immunoglobulin Pattern": "Very high IgE (over 1,000 IU/mL)",
                    "Other Key Lab Finding": "Blood and tissue eosinophilia",
                    "Confirmatory Test": "Elevated IgE plus STAT3 genetic testing"
                }
            }
        },
        {
            "slug": "clinical_presentations",
            "images": {"Hyper-IgE Syndrome": "pic_img/fig-immuno-15-04.jpg"},
            "title": "Clinical Presentations",
            "subtitle": "Match each IEI to its hallmark, infections, and distinctive feature",
            "categories": ["Hallmark / Triad", "Characteristic Infections", "Distinctive Feature"],
            "data": {
                "Selective IgA Deficiency": {
                    "Hallmark / Triad": "Often asymptomatic; mild mucosal disease",
                    "Characteristic Infections": "Recurrent ear, sinus, and GI infections",
                    "Distinctive Feature": "Anaphylaxis risk with blood transfusion"
                },
                "X-linked Hyper-IgM Syndrome": {
                    "Hallmark / Triad": "Severe infections in first 2 years, males",
                    "Characteristic Infections": "Bacteria, viruses, fungi, parasites; protracted diarrhea",
                    "Distinctive Feature": "Opportunistic infections from poor macrophage activation"
                },
                "Hyper-IgE Syndrome": {
                    "Hallmark / Triad": "Triad: cold abscesses, sinopulmonary infections, eczema",
                    "Characteristic Infections": "Staphylococcus aureus and pyogenic bacteria",
                    "Distinctive Feature": "Coarse facies, retained baby teeth, fractures"
                },
                "Wiskott-Aldrich Syndrome": {
                    "Hallmark / Triad": "Triad: thrombocytopenia, immunodeficiency, eczema",
                    "Characteristic Infections": "Viral, fungal, and bacterial infections",
                    "Distinctive Feature": "Bruising, bleeding, and petechiae"
                },
                "MSMD": {
                    "Hallmark / Triad": "Childhood mycobacterial disease",
                    "Characteristic Infections": "BCG or nontuberculous mycobacteria and Salmonella",
                    "Distinctive Feature": "Only weakly virulent intracellular organisms"
                }
            }
        },
        {
            "slug": "treatment_and_complications",
            "title": "Treatment and Complications",
            "subtitle": "Match each IEI to its management, complication, and special precaution",
            "categories": ["Management", "Notable Complication / Association", "Special Precaution"],
            "data": {
                "Selective IgA Deficiency": {
                    "Management": "Usually none; antibiotics if recurrent infections",
                    "Notable Complication / Association": "May later lose other antibody classes",
                    "Special Precaution": "Use IgA-deficient or washed blood products"
                },
                "CVID": {
                    "Management": "Immunoglobulin replacement and prophylactic antibiotics",
                    "Notable Complication / Association": "Bronchiectasis and non-Hodgkin lymphoma",
                    "Special Precaution": "Monitor for chronic lung disease and malignancy"
                },
                "X-linked Hyper-IgM Syndrome": {
                    "Management": "G-CSF, Ig replacement, and possible HSCT",
                    "Notable Complication / Association": "Neutropenia in about 65% of patients",
                    "Special Precaution": "Rule out HIV before making the diagnosis"
                },
                "Wiskott-Aldrich Syndrome": {
                    "Management": "Ig replacement, platelet transfusion, gene therapy, HSCT",
                    "Notable Complication / Association": "Bleeding from small, few platelets",
                    "Special Precaution": "Suspect in males with affected maternal relatives"
                },
                "Hyper-IgE Syndrome": {
                    "Management": "Prophylaxis against bacterial and fungal infections",
                    "Notable Complication / Association": "Skeletal abnormalities and easily broken bones",
                    "Special Precaution": "Cold abscesses lack classic inflammatory signs"
                }
            }
        }
    ]
}
