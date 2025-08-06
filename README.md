# 🎯 HubSpot Detector

A Python script that automatically detects whether websites use HubSpot by analyzing their HTML content for HubSpot-specific patterns and identifiers.

## 📊 Latest Results

**Full Dataset Analysis (703 websites):**
- ✅ **HubSpot detected: 423** (63.1% success rate)
- ❌ **No HubSpot: 247**
- ⚠️ **Errors: 33**
- 📈 **Total processed: 703**
- ⏱️ **Processing time: ~24 minutes**

## 🚀 Features

- **Automated Detection**: Scans websites for HubSpot analytics, tracking codes, and identifiers
- **Progress Tracking**: Real-time progress updates with ETA and timing information
- **Resume Capability**: Can resume from where it left off if interrupted
- **Test Mode**: `--test_run` flag for testing with a small batch
- **Error Handling**: Graceful handling of connection issues and timeouts
- **Detailed Reporting**: Comprehensive summary with success rates and statistics

## 🛠️ Setup

### Prerequisites
- Python 3.9+
- pip (Python package installer)

### Installation

1. **Clone or download the project**
   ```bash
   cd "HS Web Scraping"
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment**
   ```bash
   # On macOS/Linux:
   source venv/bin/activate
   
   # On Windows:
   .\venv\Scripts\Activate.ps1
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 📁 Project Structure

```
HS Web Scraping/
├── hs-detector.py          # Main script
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── input/
│   └── 06-08-2025.csv    # Input CSV file with websites
├── output/
│   ├── hubspot_usage_checked.csv      # Full results
│   └── hubspot_usage_checked_test.csv # Test results
└── venv/                  # Virtual environment
```

## 🎯 Usage

### Test Run (Recommended First)
Test the script with 10 websites to verify everything works:

```bash
python hs-detector.py --test_run
```

### Full Dataset Run
Process all websites in your CSV file:

```bash
python hs-detector.py
```

## 📋 Input Format

Your CSV file must contain a `Website` column with URLs. Example:

```csv
Website
https://example.com
https://another-site.com
https://test-website.org
```

## 📊 Output

The script generates a CSV file with the original data plus a new `Uses HubSpot?` column:

```csv
Website,Uses HubSpot?
https://example.com,Yes
https://another-site.com,No
https://test-website.org,Error (Connection timeout)
```

### Possible Results:
- **`Yes`**: HubSpot detected on the website
- **`No`**: No HubSpot found
- **`Error (reason)`**: Connection or parsing error
- **`No Website`**: Empty or missing website field

## 🔍 Detection Patterns

The script looks for these HubSpot indicators:
- `hs-analytics` (HubSpot analytics script)
- `hs-` prefixed classes or IDs
- `HubSpot` text in HTML content

## ⚙️ Configuration

### Adjustable Settings in `hs-detector.py`:

```python
# Timeout for website requests (seconds)
response = requests.get(url, timeout=10)

# Delay between requests (seconds)
time.sleep(1)

# Progress save frequency
if (i + 1) % 10 == 0:
    # Save progress every 10 websites
```

### Custom Detection Patterns:

```python
hubspot_patterns = [
    re.compile(r'hs-analytics', re.IGNORECASE),
    re.compile(r'\bhs-', re.IGNORECASE),
    re.compile(r'HubSpot', re.IGNORECASE)
    # Add your own patterns here
]
```

## 📈 Performance

**Processing Speed:**
- Average: ~1.8 seconds per website
- 703 websites: ~24 minutes total
- Progress saved every 10 websites

**Resource Usage:**
- Memory: Low (processes one website at a time)
- Network: Moderate (1 request per website)
- CPU: Minimal (HTML parsing)

## 🔧 Troubleshooting

### Common Issues:

1. **SSL Warnings**: These are harmless warnings about SSL libraries
2. **Connection Errors**: Some websites may be down or block requests
3. **Timeout Errors**: Slow websites may not respond within 10 seconds

### Solutions:

- **Increase timeout**: Modify `timeout=10` in the script
- **Add delays**: Increase `time.sleep(1)` for rate limiting
- **Check internet**: Ensure stable internet connection
- **Verify CSV**: Make sure input file has correct format

## 📝 Dependencies

- **pandas**: Data manipulation and CSV handling
- **requests**: HTTP requests to websites
- **beautifulsoup4**: HTML parsing
- **numpy**: Numerical operations (pandas dependency)

## 🤝 Contributing

To improve the script:

1. **Add detection patterns**: Extend `hubspot_patterns` list
2. **Improve error handling**: Add specific error types
3. **Add features**: Rate limiting, proxy support, etc.
4. **Optimize performance**: Parallel processing, caching

## 📄 License

This project is for educational and research purposes.

## 🎯 Use Cases

- **Market Research**: Identify HubSpot adoption rates
- **Competitive Analysis**: Check competitors' tech stack
- **Lead Generation**: Find potential HubSpot customers
- **Data Analysis**: Study marketing tool usage patterns

---

**Last Updated**: January 2025  
**Version**: 1.0  
**Author**: Mauricio Andres Rodriguez