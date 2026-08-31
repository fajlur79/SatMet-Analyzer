<h1 align="center">SatMet-Analyzer</h1>

<div align="center">
  <img src="https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54" alt="Python">
  <img src="https://img.shields.io/badge/shell_script-%23121011.svg?style=for-the-badge&logo=gnu-bash&logoColor=white" alt="Shell Script">
  <img src="https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/Matplotlib-%2311557c.svg?style=for-the-badge&logo=python&logoColor=white" alt="Matplotlib">
  <img src="https://img.shields.io/badge/xarray-%2338466b.svg?style=for-the-badge&logo=python&logoColor=white" alt="xarray">
  <img src="https://img.shields.io/badge/datetime-%233776AB.svg?style=for-the-badge&logo=python&logoColor=white" alt="datetime">
  <img src="https://img.shields.io/badge/NetCDF-%23035096.svg?style=for-the-badge" alt="NetCDF">
</div>

<br>
<br>

<div align=center>SatMet-Analyzer is an automated Python-based backend pipeline for extracting, analyzing, and visualizing Time Series NetCDF (`.nc`) datasets. The system dynamically reads data variables, handles spatial extraction, and generates high-resolution temporal plots. The tool is designed to analyze any Area-Averaged NetCDF dataset globally.
</div>

## Features

- **Single Entry Point:** The entire application is managed through a single execution command.
- **Automated Data Discovery:** The Python application automatically detects `.nc` files or extracts datasets from `.zip` archives on the fly.
- **Smart Environment Setup:** Actively checks for the virtual environment and provides interactive prompts to initialize it seamlessly if missing.
- **Dependency Management:** Automatically cleanly installs all required libraries (`xarray`, `pandas`, `matplotlib`, `netCDF4`, `datetime`).
- **Dynamic Parsing:** Detects native units and performs smart conversions (e.g., automatically converting Kelvin to Celsius).
- **Data Visualization:** Generates a statistical summary and interactive or downloadable high-resolution plots with dynamic, timestamped filenames (e.g., `_2026-08-31-23-10.png`).

## Dataset Requirements

- **Format:** NetCDF (`.nc`) or a `.zip` archive containing the `.nc` file.
- **Type:** Time Series, Area-Averaged.

## Prerequisites

- Python 3
- `bash` environment
- `unzip` utility (for handling zipped datasets)

## Installation & Usage

1. **Clone the Repository:**
    ```bash
    git clone [https://github.com/fajlur79/SatMet-Analyzer.git](https://github.com/fajlur79/SatMet-Analyzer.git)
    cd SatMet-Analyzer
    ```
2. **Prepare the Data:** Place your downloaded `.zip` or `.nc` dataset into the root directory of the project.
3. **Grant Permissions:** Make the bash scripts executable by running the following command in your terminal:
    ```bash
    chmod +x setup.sh run.sh
    ```
4. **Run the Application:** Start the application directly. If it is your first time, it will automatically prompt you to initialize the environment:
    ```bash
    ./run.sh
    ```

### Advanced Execution Options

If you prefer to bypass the virtual environment entirely and rely on system-level packages, you can use the system flag:

```bash
./run.sh --system
```

_Note: If you run system Python on strict environments that enforce PEP 668, global pip installations are blocked. You will need to ensure the core dependencies are installed via your system package manager before proceeding._

## Output

The script will output a statistical summary to the console and prompt you to either view the plot interactively or save it locally. Saved plots are generated as high-resolution PNG files tagged with the current date.

## License
This project is licensed under the terms of the license found in the [LICENSE](LICENSE) file.
