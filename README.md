# CoSMPAD

**Comparative Secretory Microbial Preprotein Activity Database**

[![Live Database](https://img.shields.io/badge/Live_Database-cosmpad.tbp--klipp.science-4b8aff)](https://cosmpad.tbp-klipp.science/)
[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-FF4B4B)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

<p align="center">
  <img src="Fig_1_Abstract.png" alt="CoSMPAD overview" width="800">
</p>

## About

CoSMPAD is a curated database of experimental secretion data for recombinant proteins
expressed with different signal peptides (SPs). It consolidates more than **20 types of
experimental information** reported for **50 proteins** secreted via different SPs,
including sequence features, expression hosts, promoters, cultivation conditions and
measured enzyme activity.

CoSMPAD aims to:

- Serve as a reference for the recombinant protein research community.
- Enable the development of analytical and predictive models by analysing the impact of
  different determinants on secreted protein expression.

🌐 **Access the live database:** <https://cosmpad.tbp-klipp.science/>

🔧 **Feature extraction & SP-type prediction tools:**
<https://github.com/Umorator/CoSMPAD_tools>

## Features

- **Search** — cascading filters over species, host, protein, promoter, SP name and
  reference; download filtered results as CSV.
- **Statistics** — interactive distributions of species, proteins, promoters, SP types
  and cultivation flasks.
- **Feature download** — retrieve matching signal-peptide feature rows
  (`Features_database/sp_plus25.csv`) for any filtered subset.
- **Contribute** — download the submission template and send new data by email.

## Repository structure

```
├── 1_Home.py                 # Streamlit entry point (overview + statistics)
├── pages/
│   ├── 2_Search.py           # Filtering, plotting and CSV downloads
│   ├── 3_Tutorial.py         # Usage tutorial
│   ├── 4_Contribute & Contact us!.py
│   └── 5_Imprint.py
├── footer.py                 # Shared footer component
├── CoSMPAD.csv               # Main database
├── Features_database/sp_plus25.csv  # SP sequence features
├── Template.csv              # Data submission template
├── Dockerfile
└── requirements.txt
```

## Getting started

### Run locally

```bash
git clone https://github.com/Umorator/CoSMPAD_repo.git
cd CoSMPAD_repo
pip install -r requirements.txt
streamlit run 1_Home.py
```

The app opens at <http://localhost:8501>.

### Run with Docker

```bash
docker build -t cosmpad .
docker run -p 8501:8501 cosmpad
```

## Contributing

Contributions of new secretion experiments are welcome: download `Template.csv`
(also available inside the app under *Contribute*), fill it in following the included
example, and send it to us by email.

## Contact

Humboldt-Universität zu Berlin, Institute of Biology, Theoretical Biophysics,
10099 Berlin, Germany

- Prof. Dr. Edda Klipp — <edda.klipp@hu-berlin.de>
- M.Sc. Rafael Moran — <morantor@hu-berlin.de>
- Group page: <https://rumo.biologie.hu-berlin.de/tbp/index.php/en/>

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file.
