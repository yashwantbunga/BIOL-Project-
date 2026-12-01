Lung Tissue Classification Using Gene Expression
Team: Yashwant Bunga and Vinay Ilapuram
Course: BIOL 5340 — Bioinformatics

Open the final notebook in Google Colab
Research question
Can 100 gene-expression probe sets classify lung tumor and non-tumor tissue with mean balanced accuracy no more than five percentage points below 500 probe sets, for both logistic regression and random forest?

The project compares two feature-set sizes using the same patient-grouped validation folds. The five-point rule is a descriptive project criterion, not a formal statistical equivalence test.
Dataset
The project uses GSE10072, a public microarray dataset from NCBI Gene Expression Omnibus.
- 107 tissues: 58 tumor and 49 non-tumor.
- 74 patients, including patients with more than one tissue sample.
- 22,283 probe sets on the Affymetrix GPL96 platform.
- Input files: compressed Series Matrix text file and platform annotations.
The notebook downloads these files directly from NCBI. No account, manual dataset upload, or raw CEL-file download is needed. The submitted RMA-processed values are retained without another log transformation. Quality checks found no missing expression values, constant probes, duplicate expression profiles, or unresolved patient identifiers. Missing and multiple gene mappings are flagged in the annotations.
Repository files
File	Purpose
Lung_Tissue_Classification_Final.ipynb	Main executed notebook with data checks, model comparisons, figures, and biological notes.
README.md	Project description, results, file catalog, and running instructions.
ai_usage.md	AI assistance, verification, and data-privacy statement.
environment.yml	Conda setup with the analysis package versions recorded in the saved run.


If an earlier Lung_Tissue_Classification_Updated_(1).ipynb remains in the repository, it is a previous version. Use the final notebook for this project.
Run in Google Colab
1. Open the final notebook using the Colab link above.
2. Select a CPU runtime. A GPU is not needed.
3. Choose Runtime > Run all. Internet access is needed for the public data downloads.
4. Check that the analysis finishes without errors and review the displayed outputs.
5. Save the executed notebook with its outputs using File > Download > Download .ipynb, or save a copy to GitHub.
No ZIP download is required. The notebook writes downloaded data and calculated outputs into its working directory. Colab files are temporary, so download any separate figures or tables you want to keep before closing the runtime.

environment.yml is for local Conda use; uploading it to GitHub does not change Colab's installed packages. Colab updates its runtime over time. Compare the versions printed near the start of the notebook with those recorded below before interpreting differences between runs.
Run locally with Conda
Download or clone the repository, open a terminal in its directory, and run:
conda env create -f environment.yml
conda activate lung-tissue-classification
python -m ipykernel install --user --name lung-tissue-classification --display-name "Lung Tissue Classification"
jupyter lab Lung_Tissue_Classification_Final.ipynb
Select the Lung Tissue Classification kernel, then run the notebook from top to bottom. The environment file pins the five analysis packages printed by the saved run and uses Python 3.13. It is not a complete lock file for the original Colab runtime; transitive dependencies and notebook-interface packages may differ.
Methods
- Five-fold StratifiedGroupKFold with random seed 42. Samples from one patient remain together in each fold.
- Identical folds for the dummy baseline and all four trained model configurations.
- Median imputation, zero-variance filtering, and ANOVA feature selection fitted separately on each training fold.
- Either 100 or 500 selected probes. Logistic regression also uses standard scaling.
- Logistic regression: C = 1, balanced class weights, and up to 5,000 iterations.
- Random forest: 200 trees, minimum leaf size of two, balanced class weights, and seed 42.
- Most-frequent-class dummy classifier as the baseline.
- Primary metric: balanced accuracy. Additional metrics: tumor-class F1, ROC AUC, and out-of-fold confusion matrices.
For each classifier, the 500-probe balanced accuracy is subtracted from the 100-probe score within each fold. A mean difference of at least −5 percentage points meets the project criterion. Both classifiers must meet it.
Completed results
These values come from the saved outputs of the final notebook.
Model	Probes	Balanced accuracy, mean ± SD (%)	Mean tumor F1	Mean ROC AUC
Dummy baseline	—	50.00 ± 0.00	0.7066	0.5000
Logistic regression	100	98.38 ± 2.25	0.9831	1.0000
Logistic regression	500	98.38 ± 2.25	0.9831	1.0000
Random forest	100	99.09 ± 2.03	0.9905	1.0000
Random forest	500	98.38 ± 2.25	0.9831	1.0000


The mean paired change from 500 to 100 probes was 0.00 percentage points for logistic regression and +0.71 percentage points for random forest. Both met the five-point criterion within this dataset.

The 100-probe random forest correctly classified 48 of 49 non-tumor samples and all 58 tumor samples. The other three trained configurations correctly classified 47 non-tumor samples and all 58 tumor samples.

Biological interpretation is complete for the ten displayed probes. All ten appeared in every training fold and had lower mean expression in tumor tissue. The notebook includes their heatmap, group means, annotation flags, and short biological notes with source URLs. Other probes tied in selection frequency; ties were ordered by probe identifier. These ten are examples of consistent selections rather than a unique set of the ten best genes.
Files produced when the notebook runs
The working directory is /content/Lung_Tissue_Phase1 in Colab, or Lung_Tissue_Phase1 inside the current directory when running locally. The folder name is retained from the initial project stage.
- raw/: downloaded compressed GEO files.
- prepared/: expression matrices, sample metadata, probe annotations, quality checks, fold assignments and indices, configuration, download checksums, and pipeline source.
- results/: fold scores, model summary, held-out predictions, selected probes, feature-set comparison, selection frequencies, expression means, and biological notes.
- figures/: data checks, model comparison, confusion matrices, and the selected-probe heatmap.
These generated folders describe notebook outputs, not additional files already committed to this repository.
Software versions from the saved run
Component	Version
Python	3.13.18
NumPy	2.4.6
pandas	2.2.3
scikit-learn	1.6.1
Matplotlib	3.10.0
requests	2.32.4


A fixed seed does not guarantee identical results across software versions. Changes to fold construction or model implementations can affect the results. Keep the executed notebook and use its recorded versions and fold assignments when comparing runs.
Limitations
The analysis uses one small cohort and inherits the original study's joint RMA normalization. Patient grouping reduces overlap between related tissues across folds, but no independent or clinical validation was performed. Expression differences may reflect tissue cell composition as well as gene regulation. The selected-probe heatmap and group means are descriptive; no differential-expression significance tests were performed. Probe sets do not always map to one unique gene.

Future work would evaluate the fixed workflow in an independent dataset. The results do not establish clinical biomarkers or diagnostic performance in new populations.
Team contributions
Yashwant Bunga: Classification workflow, comparison of logistic regression and random forest, evaluation metrics, performance figures, and the methods and results sections. Yashwant also manages the GitHub uploads and project documentation.

Vinay Ilapuram: Data preparation and quality checks, patient and tissue metadata, probe annotations, expression heatmap, and biological interpretation. Vinay also contributes to the background and discussion, including biological sources and limitations.

Both members review the notebook outputs and final report.
AI use
ChatGPT assisted with project planning, notebook code, debugging, biological-note wording, and project documentation. It also helped prepare the report, presentation, and speaking script. Scores come from the executed analysis. See [ai_usage.md](ai_usage.md) for the assistance and verification record.
References
- Landi et al. (2008). Gene expression signature of cigarette smoking and its role in lung adenocarcinoma development and survival. PLoS ONE, 3(2), e1651. https://doi.org/10.1371/journal.pone.0001651
- NCBI GEO. GSE10072 dataset and GPL96 platform records, linked above.
- Pedregosa et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825–2830. https://www.jmlr.org/papers/v12/pedregosa11a.html
- Gene-function sources are listed beside the biological notes in the notebook, including N
