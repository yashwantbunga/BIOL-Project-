AI Use and Verification
How ChatGPT was used
ChatGPT supported project by helped debug errors and refine parts of the notebook code. It also helped organize biological notes and improve the wording and structure of the report, slides, speaking notes, and repository documentation.
Team work
We ran the notebook in Google Colab and used its saved tables and figures to address our research question. Our work included checking outputs, examining model comparisons, preparing the submission, and maintaining the GitHub repository. Individual responsibilities are described in the README and report.
Verification
The executed notebook includes checks for:
- Alignment between expression values, sample labels, and patient identifiers.
- Keeping samples from the same patient together during cross-validation.
- Fitting preprocessing and feature selection within training folds only.
- Using the same folds across models and recording held-out predictions.
Reported scores come from the executed analysis. Biological notes include source URLs and flag ambiguous gene mappings. AI suggestions were reviewed alongside notebook outputs and source information, rather than used as scientific references.
Reproducibility and privacy
The final notebook retains its outputs and records software versions and random seed 42. The README explains how to run it, and environment.yml documents a local setup using the recorded analysis-package versions. Related AI requests and revisions are retained in the project ChatGPT conversation.

The dataset is publicly available through NCBI GEO. No private patient information was supplied to ChatGPT. The team remains responsible for the final submission and for explaining the methods, results, and limitations.
