#!/usr/bin/env python3
"""
Script to extract tabular data from PDF files containing GBA ward 
information and save to CSV format.
"""

import os
import re
import pandas as pd
import PyPDF2
import pdfplumber
from pathlib import Path
import logging

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def extract_tables_from_pdf(pdf_path):
    """
    Extract tables from PDF using pdfplumber.
    """
    tables = []
    
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages):
                logger.info(f"Processing page {page_num + 1} of {len(pdf.pages)}")
                
                # Extract tables from the page
                page_tables = page.extract_tables()
                
                if page_tables:
                    for table in page_tables:
                        if table and len(table) > 1:  # Ensure table has header and data
                            tables.append(table)
                            
    except Exception as e:
        logger.error(f"Error processing {pdf_path}: {str(e)}")
        
    return tables

def clean_table_data(table):
    """
    Clean and process table data.
    """
    if not table or len(table) < 2:
        return []
    
    # Get header row
    header = table[0]
    
    # Clean header
    cleaned_header = []
    for col in header:
        if col:
            cleaned_col = str(col).strip()
            cleaned_header.append(cleaned_col)
        else:
            cleaned_header.append("")
    
    # Process data rows
    cleaned_rows = []
    for row in table[1:]:
        if row and any(cell for cell in row if cell):  # Skip empty rows
            cleaned_row = []
            for cell in row:
                if cell:
                    cleaned_cell = str(cell).strip()
                    cleaned_row.append(cleaned_cell)
                else:
                    cleaned_row.append("")
            cleaned_rows.append(cleaned_row)
    
    return [cleaned_header] + cleaned_rows

def process_pdf_file(pdf_path):
    """
    Process a single PDF file and extract ward data.
    """
    logger.info(f"Processing: {pdf_path}")
    
    # Extract tables from PDF
    tables = extract_tables_from_pdf(pdf_path)
    
    all_rows = []
    
    for table in tables:
        cleaned_table = clean_table_data(table)
        
        if len(cleaned_table) > 1:  # Has header and data
            header = cleaned_table[0]
            data_rows = cleaned_table[1:]
            
            # Process each data row
            for row in data_rows:
                if len(row) > 0:  # Ensure row has data
                    # Pad row to match header length if needed
                    while len(row) < len(header):
                        row.append("")
                    all_rows.append(row)
    
    return all_rows

def clean_wards_data(df):
    """
    Clean the wards DataFrame by:
    1. Dropping rows where Column_1 contains "TOTAL"
    2. Updating column names to be more descriptive
    """
    logger.info("Cleaning ward data...")
    
    # Store original count
    original_count = len(df)
    
    # Drop rows where Column_1 contains "TOTAL"
    df = df[~df['Column_1'].astype(str).str.contains('TOTAL', case=False, na=False)]
    removed_count = original_count - len(df)
    
    # Update column names to be more descriptive
    new_column_names = [
        'Sl_No',            # Column_1 (original first column)
        'Corporation_Name', # Column_2 (original second column - corporation name)
        'Assembly_Name',    # Column_3 (original third column - assembly name)
        'Ward_No_Name',     # Column_4 (original fourth column)
        'TOT_P',            # Column_5
        'TOT_M',            # Column_6
        'TOT_F',            # Column_7
        'SC_P',             # Column_8
        'SC_Percent',       # Column_9
        'SC_M',             # Column_10
        'SC_F',             # Column_11
        'ST_P',             # Column_12
        'ST_Percent',       # Column_13
        'ST_M',             # Column_14
        'ST_F'              # Column_15
    ]
    
    # Only rename columns that exist in the DataFrame
    existing_columns = df.columns.tolist()
    rename_dict = {}
    
    for i, new_name in enumerate(new_column_names):
        if i < len(existing_columns):
            rename_dict[existing_columns[i]] = new_name
    
    df = df.rename(columns=rename_dict)

    # Convert Sl_No to int
    df['Sl_No'] = df['Sl_No'].astype(int)
    
    return df

def main():
    """
    Main function to process all PDF files and create CSV.
    """
    # Define paths
    raw_pdf_dir = Path("raw/pdf")
    data_dir = Path("data")
    output_csv = data_dir / "wards.csv"
    
    # Ensure data directory exists
    data_dir.mkdir(exist_ok=True)
    
    # Get all PDF files
    pdf_files = list(raw_pdf_dir.glob("*.pdf"))
    logger.info(f"Found {len(pdf_files)} PDF files to process")
    
    all_ward_data = []
    
    # Process each PDF file
    for pdf_file in pdf_files:
        try:
            ward_data = process_pdf_file(pdf_file)
            all_ward_data.extend(ward_data)
            logger.info(f"Extracted {len(ward_data)} rows from {pdf_file.name}")
        except Exception as e:
            logger.error(f"Failed to process {pdf_file.name}: {str(e)}")
    
    if not all_ward_data:
        logger.warning("No data extracted from any PDF files")
        return
    
    # Create DataFrame
    # Determine the maximum number of columns needed
    max_cols = max(len(row) for row in all_ward_data) if all_ward_data else 0
    
    # Create column names
    column_names = []
    for i in range(max_cols): 
        column_names.append(f"Column_{i+1}")
    
    # Pad all rows to have the same length
    padded_data = []
    for row in all_ward_data:
        padded_row = row + [""] * (max_cols - len(row))
        padded_data.append(padded_row)
    
    df = pd.DataFrame(padded_data, columns=column_names)
    
    # Clean the data (remove TOTAL rows and update column names)
    df = clean_wards_data(df)
    
    # Sort by Corporation, Assembly, and Ward Name
    df = df.sort_values(["Corporation_Name", "Assembly_Name", "Sl_No"], ascending=[True, True, True],)
    
    # Save to CSV
    df.to_csv(output_csv, index=False)
    logger.info(f"Saved {len(df)} rows to {output_csv}")

if __name__ == "__main__":
    main()
