"""
Data processing utilities for Excel files and data operations
"""

import pandas as pd
import os
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
from ..utils.logger import logger


class DataProcessor:
    """Handles data processing operations for the web scraper"""
    
    def __init__(self):
        self.supported_formats = ['.xlsx', '.xls', '.csv']
    
    def read_urls_from_file(self, file_path: str) -> Tuple[List[str], Optional[str]]:
        """
        Read URLs from Excel/CSV file
        
        Returns:
            Tuple of (urls_list, error_message)
        """
        try:
            file_path = Path(file_path)
            
            if not file_path.exists():
                return [], f"File not found: {file_path}"
            
            if file_path.suffix.lower() not in self.supported_formats:
                return [], f"Unsupported file format: {file_path.suffix}"
            
            # Read file based on format
            if file_path.suffix.lower() == '.csv':
                df = pd.read_csv(file_path)
            else:
                df = pd.read_excel(file_path)
            
            if df.empty:
                return [], "File is empty"
            
            # Look for URL columns (case insensitive)
            url_columns = []
            for col in df.columns:
                col_lower = col.lower()
                if any(keyword in col_lower for keyword in ['url', 'link', 'website', 'address']):
                    url_columns.append(col)
            
            if not url_columns:
                return [], "No URL column found. Please ensure your file has a column with 'URL', 'Link', 'Website', or 'Address' in the header."
            
            # Use the first URL column found
            url_column = url_columns[0]
            urls = df[url_column].dropna().astype(str).tolist()
            
            # Filter out empty strings and validate URLs
            valid_urls = []
            for url in urls:
                url = url.strip()
                if url and (url.startswith('http://') or url.startswith('https://')):
                    valid_urls.append(url)
            
            if not valid_urls:
                return [], "No valid URLs found in the file"
            
            logger.info(f"Successfully read {len(valid_urls)} URLs from {file_path}")
            return valid_urls, None
            
        except Exception as e:
            error_msg = f"Error reading file: {str(e)}"
            logger.error(error_msg)
            return [], error_msg
    
    def create_sample_excel(self, output_path: str = "sample_urls.xlsx") -> bool:
        """Create a sample Excel file with URL structure"""
        try:
            sample_data = {
                'URL': [
                    'https://example1.com',
                    'https://example2.com',
                    'https://example3.com'
                ],
                'Description': [
                    'Sample website 1',
                    'Sample website 2', 
                    'Sample website 3'
                ]
            }
            
            df = pd.DataFrame(sample_data)
            df.to_excel(output_path, index=False)
            
            logger.info(f"Sample Excel file created: {output_path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to create sample file: {e}")
            return False
    
    def validate_urls(self, urls: List[str]) -> Tuple[List[str], List[str]]:
        """
        Validate URLs and return valid and invalid ones
        
        Returns:
            Tuple of (valid_urls, invalid_urls)
        """
        valid_urls = []
        invalid_urls = []
        
        for url in urls:
            url = url.strip()
            if url and (url.startswith('http://') or url.startswith('https://')):
                valid_urls.append(url)
            else:
                invalid_urls.append(url)
        
        return valid_urls, invalid_urls
    
    def format_results_for_display(self, results: List[Dict[str, Any]]) -> pd.DataFrame:
        """Format results for better display in GUI"""
        if not results:
            return pd.DataFrame()
        
        df = pd.DataFrame(results)
        
        # Reorder columns for better display
        column_order = [
            'URL', 'Due_Amount', 'Status', 'Page_Title', 
            'Extraction_Time', 'Processing_Time', 'Error'
        ]
        
        # Add any missing columns
        for col in column_order:
            if col not in df.columns:
                df[col] = ''
        
        # Reorder and select only display columns
        display_columns = [col for col in column_order if col in df.columns]
        df = df[display_columns]
        
        # Format processing time
        if 'Processing_Time' in df.columns:
            df['Processing_Time'] = df['Processing_Time'].fillna('N/A')
        
        # Format extraction time
        if 'Extraction_Time' in df.columns:
            df['Extraction_Time'] = df['Extraction_Time'].fillna('N/A')
        
        return df
    
    def export_results_advanced(self, results: List[Dict[str, Any]], output_path: str, 
                               include_summary: bool = True) -> bool:
        """Export results with advanced formatting and summary"""
        try:
            if not results:
                logger.warning("No results to export")
                return False
            
            df = pd.DataFrame(results)
            
            # Create Excel writer
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                # Main results sheet
                df.to_excel(writer, sheet_name='Scraping_Results', index=False)
                
                # Summary sheet
                if include_summary:
                    self._create_summary_sheet(writer, results)
                
                # Statistics sheet
                self._create_statistics_sheet(writer, results)
                
                # Format main sheet
                self._format_results_sheet(writer.sheets['Scraping_Results'])
            
            logger.info(f"Advanced export completed: {output_path}")
            return True
            
        except Exception as e:
            logger.error(f"Advanced export failed: {e}")
            return False
    
    def _create_summary_sheet(self, writer: pd.ExcelWriter, results: List[Dict[str, Any]]):
        """Create summary sheet with key metrics"""
        try:
            df = pd.DataFrame(results)
            
            # Calculate summary statistics
            total_urls = len(results)
            successful = len(df[df['Status'] == 'Success'])
            failed = len(df[df[df['Status'] != 'Success']])
            
            # Due amount analysis
            due_amounts = df[df['Due_Amount'] != 'Not found']['Due_Amount']
            if not due_amounts.empty:
                try:
                    # Try to convert to numeric for analysis
                    numeric_amounts = pd.to_numeric(due_amounts, errors='coerce')
                    if not numeric_amounts.isna().all():
                        total_due = numeric_amounts.sum()
                        avg_due = numeric_amounts.mean()
                        min_due = numeric_amounts.min()
                        max_due = numeric_amounts.max()
                    else:
                        total_due = avg_due = min_due = max_due = "N/A"
                except:
                    total_due = avg_due = min_due = max_due = "N/A"
            else:
                total_due = avg_due = min_due = max_due = "N/A"
            
            summary_data = {
                'Metric': [
                    'Total URLs Processed',
                    'Successful Scrapes',
                    'Failed Scrapes',
                    'Success Rate (%)',
                    'Total Due Amount',
                    'Average Due Amount',
                    'Minimum Due Amount',
                    'Maximum Due Amount',
                    'Export Date',
                    'Export Time'
                ],
                'Value': [
                    total_urls,
                    successful,
                    failed,
                    f"{(successful/total_urls*100):.1f}%" if total_urls > 0 else "0%",
                    total_due,
                    avg_due,
                    min_due,
                    max_due,
                    datetime.now().strftime('%Y-%m-%d'),
                    datetime.now().strftime('%H:%M:%S')
                ]
            }
            
            summary_df = pd.DataFrame(summary_data)
            summary_df.to_excel(writer, sheet_name='Summary', index=False)
            
            # Format summary sheet
            self._format_summary_sheet(writer.sheets['Summary'])
            
        except Exception as e:
            logger.error(f"Error creating summary sheet: {e}")
    
    def _create_statistics_sheet(self, writer: pd.ExcelWriter, results: List[Dict[str, Any]]):
        """Create statistics sheet with detailed analysis"""
        try:
            df = pd.DataFrame(results)
            
            # Status distribution
            status_counts = df['Status'].value_counts()
            status_df = pd.DataFrame({
                'Status': status_counts.index,
                'Count': status_counts.values,
                'Percentage': (status_counts.values / len(df) * 100).round(1)
            })
            
            # Processing time analysis
            if 'Processing_Time' in df.columns:
                processing_times = df['Processing_Time'].str.replace('s', '').astype(float, errors='ignore')
                if not processing_times.isna().all():
                    time_stats = {
                        'Metric': ['Min Time', 'Max Time', 'Average Time', 'Total Time'],
                        'Value': [
                            f"{processing_times.min():.2f}s",
                            f"{processing_times.max():.2f}s",
                            f"{processing_times.mean():.2f}s",
                            f"{processing_times.sum():.2f}s"
                        ]
                    }
                    time_df = pd.DataFrame(time_stats)
                else:
                    time_df = pd.DataFrame({'Metric': ['No time data'], 'Value': ['N/A']})
            else:
                time_df = pd.DataFrame({'Metric': ['No time data'], 'Value': ['N/A']})
            
            # Write statistics
            status_df.to_excel(writer, sheet_name='Statistics', index=False, startrow=0)
            time_df.to_excel(writer, sheet_name='Statistics', index=False, startrow=len(status_df) + 3)
            
            # Format statistics sheet
            self._format_statistics_sheet(writer.sheets['Statistics'])
            
        except Exception as e:
            logger.error(f"Error creating statistics sheet: {e}")
    
    def _format_results_sheet(self, worksheet):
        """Format the main results sheet"""
        try:
            # Define styles
            header_font = Font(bold=True, color="FFFFFF")
            header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
            header_alignment = Alignment(horizontal="center", vertical="center")
            
            # Apply header formatting
            for cell in worksheet[1]:
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = header_alignment
            
            # Auto-adjust column widths
            for column in worksheet.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                worksheet.column_dimensions[column_letter].width = adjusted_width
            
            # Add borders
            thin_border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
            
            for row in worksheet.iter_rows(min_row=1, max_row=worksheet.max_row):
                for cell in row:
                    cell.border = thin_border
                    
        except Exception as e:
            logger.error(f"Error formatting results sheet: {e}")
    
    def _format_summary_sheet(self, worksheet):
        """Format the summary sheet"""
        try:
            # Apply similar formatting as results sheet
            self._format_results_sheet(worksheet)
            
            # Make it more compact
            for column in worksheet.columns:
                column_letter = column[0].column_letter
                worksheet.column_dimensions[column_letter].width = 25
                
        except Exception as e:
            logger.error(f"Error formatting summary sheet: {e}")
    
    def _format_statistics_sheet(self, worksheet):
        """Format the statistics sheet"""
        try:
            # Apply similar formatting as results sheet
            self._format_results_sheet(worksheet)
            
            # Make it more compact
            for column in worksheet.columns:
                column_letter = column[0].column_letter
                worksheet.column_dimensions[column_letter].width = 20
                
        except Exception as e:
            logger.error(f"Error formatting statistics sheet: {e}")
    
    def get_file_info(self, file_path: str) -> Dict[str, Any]:
        """Get information about a file"""
        try:
            file_path = Path(file_path)
            if not file_path.exists():
                return {"error": "File not found"}
            
            stat = file_path.stat()
            return {
                "name": file_path.name,
                "size": f"{stat.st_size / 1024:.1f} KB",
                "modified": datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
                "type": file_path.suffix.lower(),
                "exists": True
            }
        except Exception as e:
            return {"error": str(e)}
