"""
Optimized web scraper with advanced features and error handling
"""

import time
import gc
from typing import Dict, List, Optional, Tuple, Any
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, as_completed
from ..utils.logger import logger


class WebScraper:
    """Advanced web scraper with multiple extraction strategies"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.driver = None
        self.wait_timeout = config.get('timeout', 10)
        self.retry_attempts = config.get('retry_attempts', 3)
        self.max_workers = config.get('max_workers', 3)
        
        # Extraction selectors for different scenarios
        self.selectors = {
            'due_amount': [
                # Specific due amount selectors
                "input[name='totalDue']",
                "input[id*='totalDue']",
                "input[id*='due']",
                "input[placeholder*='due']",
                "input[placeholder*='amount']",
                "input[aria-label*='due']",
                "input[aria-label*='amount']",
                
                # XPath selectors for due amounts
                "//input[@name='totalDue']",
                "//input[contains(@id, 'totalDue')]",
                "//input[contains(@id, 'due')]",
                "//input[contains(@placeholder, 'due')]",
                "//input[contains(@placeholder, 'amount')]",
                "//input[contains(@aria-label, 'due')]",
                "//input[contains(@aria-label, 'amount')]",
                
                # Look for text containing due amounts
                "//span[contains(text(), 'Due')]/following-sibling::*[1]",
                "//span[contains(text(), 'Amount')]/following-sibling::*[1]",
                "//div[contains(text(), 'Due')]/following-sibling::*[1]",
                "//div[contains(text(), 'Amount')]/following-sibling::*[1]",
                
                # Table-based selectors
                "//td[contains(text(), 'Due')]/following-sibling::td[1]",
                "//td[contains(text(), 'Amount')]/following-sibling::td[1]",
                "//th[contains(text(), 'Due')]/following-sibling::td[1]",
                "//th[contains(text(), 'Amount')]/following-sibling::td[1]",
                
                # Form field selectors
                "input[disabled][value]",
                "input[readonly][value]",
                "input.MuiInputBase-input[disabled]",
                "input.MuiInputBase-input[readonly]",
                
                # Generic numeric input fields
                "input[type='text'][value*='.']",
                "input[type='number']",
                "//input[@type='text' and contains(@value, '.')]",
                "//input[@type='number']"
            ],
            'general_data': [
                # General data containers
                "//div[@class='data-container']",
                "//div[contains(@class, 'data')]",
                "//div[contains(@class, 'info')]",
                "//div[contains(@class, 'details')]",
                "//div[contains(@class, 'summary')]",
                
                # Table data
                "//table[@class='data-table']//tr",
                "//table[contains(@class, 'data')]//tr",
                "//table[contains(@class, 'info')]//tr",
                
                # Form data
                "//form//input[@value]",
                "//form//input[@readonly]",
                "//form//input[@disabled]"
            ]
        }
    
    def _setup_driver(self) -> webdriver.Chrome:
        """Setup Chrome driver with optimized options"""
        try:
            options = Options()
            
            # Add configured Chrome options
            for option in self.config.get('chrome_options', []):
                options.add_argument(option)
            
            # Handle headless mode
            if self.config.get('headless_mode', False):
                options.add_argument('--headless')
            
            # Fast startup optimizations
            options.add_argument('--disable-extensions')
            options.add_argument('--disable-plugins')
            options.add_argument('--disable-images')
            options.add_argument('--disable-javascript')
            options.add_argument('--disable-css')
            options.add_argument('--disable-animations')
            options.add_argument('--disable-web-security')
            options.add_argument('--disable-features=VizDisplayCompositor')
            options.add_argument('--disable-background-timer-throttling')
            options.add_argument('--disable-backgrounding-occluded-windows')
            options.add_argument('--disable-renderer-backgrounding')
            options.add_argument('--disable-features=TranslateUI')
            options.add_argument('--disable-ipc-flooding-protection')
            
            # User agent
            options.add_argument(f'--user-agent={self.config.get("user_agent", "")}')
            
            # Performance options
            prefs = {
                "profile.default_content_setting_values": {
                    "images": 2,
                    "plugins": 2,
                    "popups": 2,
                    "geolocation": 2,
                    "notifications": 2,
                    "media_stream": 2
                }
            }
            options.add_experimental_option("prefs", prefs)
            
            # Install and setup driver with better error handling
            try:
                # Try with automatic detection first
                driver_path = ChromeDriverManager().install()
                service = Service(driver_path)
                driver = webdriver.Chrome(service=service, options=options)
            except Exception as driver_error:
                logger.warning(f"Automatic driver setup failed: {driver_error}")
                # Fallback: try to use system Chrome
                try:
                    driver = webdriver.Chrome(options=options)
                except Exception as fallback_error:
                    logger.error(f"Fallback driver setup also failed: {fallback_error}")
                    raise Exception(f"Chrome driver setup failed. Please ensure Chrome browser is installed and up to date. Error: {fallback_error}")
            
            # Set page load timeout
            driver.set_page_load_timeout(self.wait_timeout)
            driver.implicitly_wait(5)
            
            return driver
            
        except Exception as e:
            logger.error(f"Failed to setup Chrome driver: {e}")
            raise
    
    def _extract_with_selector(self, driver: webdriver.Chrome, selector: str) -> Optional[str]:
        """Extract data using a specific selector"""
        try:
            if selector.startswith('//'):
                elements = driver.find_elements(By.XPATH, selector)
            else:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
            
            if not elements:
                return None
            
            # Try to find the best element (prefer the first one with a value)
            for element in elements:
                # Try different attribute extraction methods
                for attr in ['value', 'text', 'innerText', 'innerHTML']:
                    try:
                        value = element.get_attribute(attr)
                        if value and value.strip():
                            cleaned_value = value.strip()
                            # Skip empty or very short values
                            if len(cleaned_value) > 1:
                                return cleaned_value
                    except:
                        continue
            
            return None
            
        except Exception:
            return None
    
    def _extract_data_from_page(self, driver: webdriver.Chrome, url: str) -> Dict[str, Any]:
        """Extract all available data from a page"""
        data = {
            'URL': url,
            'Due_Amount': 'Not found',
            'Page_Title': 'Not found',
            'Status': 'Unknown',
            'Extraction_Time': time.strftime('%Y-%m-%d %H:%M:%S'),
            'Error': None
        }
        
        try:
            # Get page title
            data['Page_Title'] = driver.title or 'No title'
            
            # Try to extract due amount with multiple strategies
            due_amount = None
            for selector in self.selectors['due_amount']:
                due_amount = self._extract_with_selector(driver, selector)
                if self.config.get('debug_mode', False) and due_amount:
                    logger.info(f"DEBUG: Found potential due amount '{due_amount}' with selector '{selector}'")
                if due_amount and self._validate_due_amount(due_amount):
                    if self.config.get('debug_mode', False):
                        logger.info(f"DEBUG: Validated due amount '{due_amount}' from selector '{selector}'")
                    data['Due_Amount'] = due_amount
                    data['Status'] = 'Success'
                    break
            
            # If due amount not found, try general data extraction
            if not due_amount:
                for selector in self.selectors['general_data']:
                    general_data = self._extract_with_selector(driver, selector)
                    if general_data:
                        data['General_Data'] = general_data
                        break
            
            # Additional page analysis
            try:
                data['Page_Size'] = len(driver.page_source)
                data['Has_Forms'] = len(driver.find_elements(By.TAG_NAME, "form")) > 0
                data['Has_Tables'] = len(driver.find_elements(By.TAG_NAME, "table")) > 0
            except:
                pass
                
        except Exception as e:
            data['Error'] = str(e)
            data['Status'] = 'Error'
            logger.error(f"Error extracting data from {url}: {e}")
        
        return data
    
    def _validate_due_amount(self, amount: str) -> bool:
        """Validate if the extracted amount looks like a valid due amount"""
        if not amount or amount.strip() == '':
            return False
        
        # Clean the amount
        cleaned = amount.strip()
        
        # Check if it contains numeric characters
        if not any(char.isdigit() for char in cleaned):
            return False
        
        # Check if it's a reasonable length (not too short or too long)
        if len(cleaned) < 2 or len(cleaned) > 50:
            return False
        
        # Check if it contains common currency symbols or decimal points
        valid_chars = set('0123456789.,$€£¥₹₽₩₪₦₨₫₴₸₺₼₾₿₡₢₣₤₥₦₧₨₩₪₫₭₮₯₰₱₲₳₴₵₶₷₸₹₺₻₼₽₾₿')
        if any(char in valid_chars for char in cleaned):
            return True
        
        # If it's just numbers, it's probably valid
        if cleaned.replace('.', '').replace(',', '').isdigit():
            return True
        
        return False
    
    def scrape_single_url(self, url: str) -> Dict[str, Any]:
        """Scrape a single URL with retry mechanism"""
        start_time = time.time()
        
        for attempt in range(self.retry_attempts):
            try:
                driver = self._setup_driver()
                
                # Navigate to URL
                driver.get(url)
                
                # Wait for page to load
                WebDriverWait(driver, self.wait_timeout).until(
                    EC.presence_of_element_located((By.TAG_NAME, "body"))
                )
                
                # Extract data
                data = self._extract_data_from_page(driver, url)
                
                # Calculate performance metrics
                duration = time.time() - start_time
                data['Processing_Time'] = f"{duration:.2f}s"
                
                # Log success
                logger.log_scraping_result(url, data.get('Due_Amount', 'N/A'), 'SUCCESS')
                logger.log_performance(f"scrape_single_url_{url}", duration)
                
                return data
                
            except TimeoutException:
                logger.warning(f"Timeout on attempt {attempt + 1} for {url}")
                if attempt == self.retry_attempts - 1:
                    return {
                        'URL': url,
                        'Due_Amount': 'Timeout',
                        'Status': 'Timeout',
                        'Error': 'Page load timeout',
                        'Processing_Time': f"{time.time() - start_time:.2f}s"
                    }
                    
            except Exception as e:
                logger.error(f"Error on attempt {attempt + 1} for {url}: {e}")
                if attempt == self.retry_attempts - 1:
                    return {
                        'URL': url,
                        'Due_Amount': 'Error',
                        'Status': 'Error',
                        'Error': str(e),
                        'Processing_Time': f"{time.time() - start_time:.2f}s"
                    }
                    
            finally:
                if driver:
                    try:
                        driver.quit()
                    except:
                        pass
                    gc.collect()
        
        return {
            'URL': url,
            'Due_Amount': 'Failed',
            'Status': 'Failed',
            'Error': 'All retry attempts failed',
            'Processing_Time': f"{time.time() - start_time:.2f}s"
        }
    
    def scrape_multiple_urls(self, urls: List[str], progress_callback=None) -> List[Dict[str, Any]]:
        """Scrape multiple URLs using thread pool"""
        results = []
        total_urls = len(urls)
        
        def process_url(url):
            result = self.scrape_single_url(url)
            if progress_callback:
                progress_callback(url, result, len(results) + 1, total_urls)
            return result
        
        try:
            with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
                future_to_url = {executor.submit(process_url, url): url for url in urls}
                
                for future in as_completed(future_to_url):
                    try:
                        result = future.result()
                        results.append(result)
                    except Exception as e:
                        url = future_to_url[future]
                        logger.error(f"Exception for {url}: {e}")
                        results.append({
                            'URL': url,
                            'Due_Amount': 'Exception',
                            'Status': 'Exception',
                            'Error': str(e)
                        })
                        
        except Exception as e:
            logger.error(f"Error in thread pool execution: {e}")
        
        return results
    
    def export_results(self, results: List[Dict[str, Any]], output_path: str) -> bool:
        """Export results to Excel with formatting"""
        try:
            df = pd.DataFrame(results)
            
            # Create Excel writer with formatting
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Scraping_Results', index=False)
                
                # Get workbook and worksheet
                workbook = writer.book
                worksheet = writer.sheets['Scraping_Results']
                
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
            
            logger.info(f"Results exported to {output_path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to export results: {e}")
            return False
    
    def cleanup(self):
        """Cleanup resources"""
        if self.driver:
            try:
                self.driver.quit()
            except:
                pass
        gc.collect()
