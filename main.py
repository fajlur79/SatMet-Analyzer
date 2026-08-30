import os
import glob
import sys
import zipfile
import xarray as xr
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime


START_DATE = '2026-01-01'
END_DATE = '2026-07-31'

current_date = datetime.now().strftime("%Y-%m-%d-%H-%M")
SAVE_NAME = f'kolkata_sat_met_analysis.png-${current_date}'

# Kolkata Coordinates
TARGET_LAT = 22.57
TARGET_LON = 88.36

def create_plot(df, time_coord, var_key, param_name, display_units):
    """Generates the plot dynamically based on the discovered parameter."""
    fig, ax = plt.subplots(figsize=(12, 6))
    
    ax.plot(df[time_coord], df[var_key], color='#1f77b4', linewidth=1.2)
    
    ax.set_title(f'{param_name} Time Series for Kolkata ({START_DATE} to {END_DATE})', fontsize=14, pad=15)
    ax.set_xlabel('Month', fontsize=12, fontweight='bold')
    
    # Handle the Y-axis label formatting cleanly if 'none' or '1' is the unit
    unit_label = "" if display_units in ['1', 'none', 'Unknown'] else f" ({display_units})"
    ax.set_ylabel(f'{param_name}{unit_label}', fontsize=12, fontweight='bold')
    
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
    fig.tight_layout()
    return fig

def find_or_extract_data():
    """Handles data discovery, zip extraction, and user prompts if missing."""
    while True:
        nc_files = glob.glob("*.nc")
        if nc_files:
            return nc_files
            
        zip_files = glob.glob("*.zip")
        if zip_files:
            print(f"\n\033[1;33m[Data Setup] Found archive: {zip_files[0]}. Extracting...\033[0m")
            try:
                with zipfile.ZipFile(zip_files[0], 'r') as zip_ref:
                    zip_ref.extractall(".")
                print(" \033[1;32m  Extraction complete.\033[0m")
                continue 
            except zipfile.BadZipFile:
                print(" \033[1;31m  Error: The zip file is corrupted.\033[0m")
        
        print("\n\033[1;31m[Error] No .nc or .zip dataset found in the current directory.\033[0m")
        print("  [1] Enter a custom file path or directory")
        print("  [2] View download instructions & Retry")
        print("  [3] Exit")
        
        choice = input("\nEnter choice (1/2/3): ").strip()
        
        if choice == '1':
            custom_path = input("Enter the full path to the .nc file or directory: ").strip()
            
            custom_path = os.path.expanduser(custom_path)
            
            if os.path.isfile(custom_path) and custom_path.endswith('.nc'):
                return [custom_path]
            elif os.path.isdir(custom_path):
                found_files = glob.glob(os.path.join(custom_path, "*.nc"))
                if found_files:
                    return found_files
                else:
                    print(" \033[1;31m  No .nc files found in that directory.\033[0m")
            else:
                print(" \033[1;31m  Invalid path or file type. Must be a .nc file or a valid directory.\033[0m")
                
        elif choice == '2':
            print("\n\033[1;34m--- Download Instructions ---\033[0m")
            print("1. Obtain your dataset (e.g., from Giovanni or similar portals).")
            print("2. Ensure the format is Time Series, Area-Averaged.")
            print("3. Download the .nc or .zip file and place it in this folder.")
            input("\033[1;33mPress Enter to scan the current directory again...\033[0m")
            
        elif choice == '3':
            print(" Exiting script.")
            sys.exit(0)
        else:
            print(" \033[1;31m  Invalid choice.\033[0m")

def main():
    print("\n\033[1;34m[Initializing Data Pipeline]\033[0m")
    nc_files = find_or_extract_data()

    # Menu
    if len(nc_files) == 1:
        file_path = nc_files[0]
    else:
        print("\n\033[1;33m[Multiple Datasets Found]\033[0m")
        for i, f in enumerate(nc_files):
            print(f"  [{i+1}] {f}")
            
        while True:
            try:
                choice = int(input("\nSelect a file to process (number): "))
                if 1 <= choice <= len(nc_files):
                    file_path = nc_files[choice - 1]
                    break
                else:
                    print(" \033[1;31m  Invalid selection.\033[0m Out of range.")
            except ValueError:
                print(" \033[1;31m  Please enter a valid number.\033[0m")

    print(f"\n\033[1;34m[Processing]\033[0m Analyzing dataset structure in: {file_path}")

    with xr.open_dataset(file_path).squeeze(drop=True) as ds:
        
        # --- Dynamic Parameter Detection ---
        coords = set(ds.coords.keys())
        data_vars = [v for v in ds.data_vars if v not in coords and 'bnds' not in v]
        
        if not data_vars:
            print("\033[1;31m  Could not identify a data variable in the NetCDF file.\033[0m")
            sys.exit(1)
            
        var_key = data_vars[0]
        param_name = ds[var_key].attrs.get('long_name', var_key).title()
        raw_units = str(ds[var_key].attrs.get('units', 'Unknown'))
        
        print("\n" + "="*65)
        print("\033[1;36m[Step 1: Dataset Validation]\033[0m")
        print(f"   \033[1mParameter Discovered:\033[0m {param_name} ({var_key})")
        print(f"   \033[1mNative Units:\033[0m {raw_units}")
        print("="*65)

        # --- Temporal Slicing ---
        time_coord = next((t for t in ['time', 'valid_time'] if t in ds.coords or t in ds.dims), None)
                
        if not time_coord:
            print("\n\033[1;31m  FATAL: No time dimension found in this dataset.\033[0m")
            sys.exit(1)
            
        ds_time_sliced = ds.sel({time_coord: slice(START_DATE, END_DATE)})
        
        # --- Dynamic Spatial Handling ---
        lat_coord = next((c for c in ['latitude', 'lat', 'YDim'] if c in ds.coords or c in ds.dims), None)
        lon_coord = next((c for c in ['longitude', 'lon', 'XDim'] if c in ds.coords or c in ds.dims), None)
        
        if lat_coord and lon_coord:
            has_grid = (ds_time_sliced[lat_coord].ndim > 0 and ds_time_sliced[lon_coord].ndim > 0)
            if has_grid:
                print(f"   Detected 2D Grid ({lon_coord}/{lat_coord}). Snapping to fallback coordinates...")
                ds_final = ds_time_sliced.sel({lat_coord: TARGET_LAT, lon_coord: TARGET_LON}, method='nearest')
            else:
                print("   Detected 0D single-point extraction. Processing directly...")
                ds_final = ds_time_sliced
            lat = float(ds_final[lat_coord].values)
            lon = float(ds_final[lon_coord].values)
            loc_display = f"Extracted Lat: {lat:.2f} , Lon: {lon:.2f}"
        else:
            print("   Detected pre-averaged 1D Time Series. Spatial coordinates were stripped by the server.")
            ds_final = ds_time_sliced
            loc_display = "Area-Averaged Bounding Box"
            
        # --- Smart Unit Conversion ---
        if raw_units == 'K':
            print("    Kelvin detected. Automatically converting to Celsius.")
            data_series = ds_final[var_key] - 273.15
            display_units = 'C'
        else:
            data_series = ds_final[var_key]
            display_units = raw_units
            
        df = data_series.to_dataframe().reset_index()

    print(f"\n   \033[1mLocation Setup:\033[0m ({loc_display})")
    print(f"\n\033[1;32m--- Statistical Summary ({START_DATE} to {END_DATE}) ---\033[0m")
    print(df[var_key].describe().round(4))
    print("-" * 65)

    while True:
        print("\n\033[1;33m[Options]\033[0m")
        print("  [1] Show Plot")
        print("  [2] Download (Save as PNG)")
        print("  [3] Exit")
        
        choice = input("\nEnter choice (1/2/3): ").strip()
        
        if choice == '1':
            print(" \033[1;34m  Opening plot window (close window to return to menu)...\033[0m")
            fig = create_plot(df, time_coord, var_key, param_name, display_units)
            plt.show()
        elif choice == '2':
            fig = create_plot(df, time_coord, var_key, param_name, display_units)
            fig.savefig(SAVE_NAME, dpi=300, bbox_inches='tight')
            print(f" \033[1;32m  Success!\033[0m High-res plot saved to ./{SAVE_NAME}")
        elif choice == '3':
            print(" Exiting script. Good luck evaluating your data!")
            sys.exit(0)
        else:
            print(" \033[1;31m  Invalid input.\033[0m Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()