import pandas as pd
import requests
from bs4 import BeautifulSoup
import re
import time
import os
import sys
from datetime import datetime

# Parse command line arguments
test_run = False
if len(sys.argv) > 1 and sys.argv[1] == '--test_run':
    test_run = True
    print("🧪 TEST MODE: Will process only 10 records")

# Load your CSV file
input_file = "input/06-08-2025.csv"  # Replace with your actual filename
df = pd.read_csv(input_file)

# Make sure there is a 'Website' column
if 'Website' not in df.columns:
    raise ValueError("CSV must contain a 'Website' column")

# Limit to 10 records if in test mode
if test_run:
    df = df.head(10)
    print(f"📊 Test mode: Limited to {len(df)} records")

# Define HubSpot detection patterns
hubspot_patterns = [
    re.compile(r'hs-analytics', re.IGNORECASE),
    re.compile(r'\bhs-', re.IGNORECASE),
    re.compile(r'HubSpot', re.IGNORECASE)
]

# Function to check if a website uses HubSpot
def check_hubspot(url):
    try:
        if not url.startswith("http"):
            url = "http://" + url  # Add scheme if missing
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        html = soup.prettify()
        return "Yes" if any(pattern.search(html) for pattern in hubspot_patterns) else "No"
    except Exception as e:
        return f"Error ({str(e).split(':')[0]})"

# Check if we have a partial results file to resume from
output_file = "output/hubspot_usage_checked.csv" if not test_run else "output/hubspot_usage_checked_test.csv"
results = []

if os.path.exists(output_file):
    print(f"Found existing results file: {output_file}")
    existing_df = pd.read_csv(output_file)
    if 'Uses HubSpot?' in existing_df.columns:
        results = existing_df['Uses HubSpot?'].tolist()
        processed_count = len([r for r in results if r != ''])
        print(f"Resuming from existing results. Already processed: {processed_count} websites")
    else:
        print("No 'Uses HubSpot?' column found in existing file. Starting fresh.")
else:
    print("Starting fresh analysis...")

# Apply the function to each website
total_websites = len(df)
start_time = datetime.now()

print(f"\n🚀 Starting HubSpot detection for {total_websites} websites...")
print(f"⏰ Started at: {start_time.strftime('%H:%M:%S')}")
print(f"💾 Progress will be saved every 10 websites\n")

for i, row in df.iterrows():
    # Skip if we already have a result for this row
    if i < len(results) and results[i] != '':
        continue
        
    website = row['Website']
    if pd.isna(website):
        results.append("No Website")
        continue
    
    print(f"Checking [{i+1}/{total_websites}]: {website}")
    result = check_hubspot(website)
    results.append(result)
    
    # Print current result
    if result == "Yes":
        print(f"   ✅ HubSpot detected!")
    elif result == "No":
        print(f"   ❌ No HubSpot found")
    else:
        print(f"   ⚠️  {result}")
    
    # Save progress every 10 websites (or every website in test mode)
    if test_run or (i + 1) % 10 == 0:
        temp_df = df.copy()
        temp_df["Uses HubSpot?"] = results + [''] * (len(df) - len(results))
        temp_df.to_csv(output_file, index=False)
        
        # Calculate progress and ETA
        elapsed = (datetime.now() - start_time).total_seconds()
        progress = (i + 1) / total_websites
        if progress > 0:
            eta_seconds = (elapsed / progress) * (1 - progress)
            eta_minutes = int(eta_seconds // 60)
            eta_seconds = int(eta_seconds % 60)
            
            print(f"\n💾 Progress saved: {i+1}/{total_websites} websites processed")
            print(f"⏱️  Elapsed: {int(elapsed//60)}m {int(elapsed%60)}s | ETA: {eta_minutes}m {eta_seconds}s")
            print(f"📊 Progress: {progress:.1%}\n")
    
    time.sleep(1)  # avoid hammering servers

# Save final results back to the dataframe
df["Uses HubSpot?"] = results

# Save the output
df.to_csv(output_file, index=False)
end_time = datetime.now()
total_time = (end_time - start_time).total_seconds()

print(f"\n✅ Done! Results saved to: {output_file}")
print(f"⏱️  Total time: {int(total_time//60)}m {int(total_time%60)}s")

# Print summary
yes_count = sum(1 for r in results if r == "Yes")
no_count = sum(1 for r in results if r == "No")
error_count = sum(1 for r in results if "Error" in str(r))
no_website_count = sum(1 for r in results if r == "No Website")

print(f"\n📊 Summary:")
print(f"   ✅ HubSpot detected: {yes_count}")
print(f"   ❌ No HubSpot: {no_count}")
print(f"   ⚠️  Errors: {error_count}")
print(f"   📝 No website: {no_website_count}")
print(f"   📈 Total processed: {len(results)}")
print(f"   🎯 Success rate: {yes_count/(len(results)-no_website_count-error_count)*100:.1f}%" if (len(results)-no_website_count-error_count) > 0 else "   🎯 Success rate: N/A")

if test_run:
    print(f"\n🧪 Test run completed! Run without --test_run to process the full dataset.")
