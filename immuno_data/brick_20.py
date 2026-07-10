BRICK = {
    "brick_num": 20,
    "brick_title": "Vaccines",
    "games": [
        {
            "slug": "passive_immunity_sources",
            "title": "Sources of Passive Immunity",
            "subtitle": "Match each source of transferred antibodies to its features",
            "categories": ["Natural or Artificial", "Antibody Source", "Distinguishing Feature"],
            "data": {
                "Monoclonal Antibodies": {
                    "Natural or Artificial": "Artificial",
                    "Antibody Source": "Replicated from a single B cell",
                    "Distinguishing Feature": "All bind one single antigen"
                },
                "IV Immunoglobulin (Polyclonal)": {
                    "Natural or Artificial": "Artificial",
                    "Antibody Source": "Pooled serum from many healthy donors",
                    "Distinguishing Feature": "Antibodies against many different antigens"
                },
                "Placental IgG Transfer": {
                    "Natural or Artificial": "Natural",
                    "Antibody Source": "Maternal IgG crossing the placenta to the fetus",
                    "Distinguishing Feature": "Carried by the neonatal Fc receptor (FcRn)"
                },
                "Breast Milk IgA": {
                    "Natural or Artificial": "Natural",
                    "Antibody Source": "IgA from IgA-secreting B cells in milk",
                    "Distinguishing Feature": "Protects the nursing infant's gut"
                }
            }
        },
        {
            "slug": "vaccine_types",
            "title": "Major Types of Vaccines",
            "subtitle": "Match each vaccine platform to its composition and an example",
            "categories": ["Composition", "Example", "Key Feature"],
            "data": {
                "Live Attenuated (LAV)": {
                    "Composition": "Modified, weakened but living pathogen",
                    "Example": "MMR, varicella, BCG",
                    "Key Feature": "Strong, long-lived immunity from one dose"
                },
                "Inactivated (Killed)": {
                    "Composition": "Whole pathogen killed by heat or chemicals",
                    "Example": "Hepatitis A, rabies, Salk polio",
                    "Key Feature": "Safe but needs multiple booster doses"
                },
                "mRNA": {
                    "Composition": "mRNA enclosed in a lipid nanoparticle",
                    "Example": "COVID-19 (SARS-CoV-2), RSV",
                    "Key Feature": "Host cells make the antigen themselves"
                },
                "Subunit": {
                    "Composition": "Antigenic fragment only, no whole organism",
                    "Example": "Hepatitis B, HPV, tetanus",
                    "Key Feature": "Needs an adjuvant; humoral response only"
                },
                "Viral Vector": {
                    "Composition": "Pathogen gene inside a harmless carrier virus",
                    "Example": "Ebola, adenovirus COVID-19 vaccine",
                    "Key Feature": "Carrier replicates; antigen shown on MHC"
                }
            }
        },
        {
            "slug": "subunit_subtypes",
            "title": "Subunit Vaccine Subtypes",
            "subtitle": "Match each subunit strategy to what it contains and its key point",
            "categories": ["What It Contains", "Example", "Key Point"],
            "data": {
                "Recombinant": {
                    "What It Contains": "Antigen made from a pathogen gene in a producer cell",
                    "Example": "Hepatitis B surface antigen made in yeast",
                    "Key Point": "Genetic code inserted into a producer organism"
                },
                "Virus-Like Particle": {
                    "What It Contains": "Capsid (outer shell) proteins with no viral genome",
                    "Example": "HPV vaccine",
                    "Key Point": "Non-infectious; cannot replicate"
                },
                "Toxoid": {
                    "What It Contains": "An inactivated bacterial toxin",
                    "Example": "Tetanus and diphtheria vaccines",
                    "Key Point": "Protects against toxin-mediated disease"
                },
                "Polysaccharide": {
                    "What It Contains": "Sugars from the bacterial capsule alone",
                    "Example": "Pure pneumococcal polysaccharide vaccine",
                    "Key Point": "T-independent, low-affinity, no memory"
                },
                "Conjugate": {
                    "What It Contains": "Capsular polysaccharide linked to a protein",
                    "Example": "S. pneumoniae, Hib, meningococcus",
                    "Key Point": "T-dependent; drives affinity maturation and memory"
                }
            }
        },
        {
            "slug": "vaccine_contraindications",
            "title": "When Are Vaccines Contraindicated?",
            "subtitle": "Match each scenario to its main concern and the vaccine of concern",
            "categories": ["Scenario Detail", "Main Concern", "Vaccine of Concern"],
            "data": {
                "Severe Allergic Reaction": {
                    "Scenario Detail": "Prior anaphylaxis to a vaccine component",
                    "Main Concern": "A repeat life-threatening allergic reaction",
                    "Vaccine of Concern": "Any vaccine containing that component"
                },
                "Immunodeficiency": {
                    "Scenario Detail": "e.g., HIV with a low CD4+ count",
                    "Main Concern": "Uncontrolled replication of the weakened pathogen",
                    "Vaccine of Concern": "Live attenuated vaccines"
                },
                "Pregnancy": {
                    "Scenario Detail": "Live virus could cross the placenta",
                    "Main Concern": "Congenital fetal infection and birth defects",
                    "Vaccine of Concern": "Live attenuated (MMR, varicella)"
                },
                "Acute Illness": {
                    "Scenario Detail": "Patient is currently moderately or severely ill",
                    "Main Concern": "Confusing illness signs with vaccine side effects",
                    "Vaccine of Concern": "Deferral of any vaccine"
                }
            }
        }
    ]
}
