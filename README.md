# Steam Workshop Auto-Subscriber

A Python automation script that extracts Steam Workshop URLs from HTML files and automatically subscribes to them through browser automation.

## 🎯 What does this do?

This script automates the process of bulk subscribing to Steam Workshop items. It can extract Steam Workshop links from any HTML file and then automatically visit each link to click the subscribe button.

**Use cases:**
- Bulk subscribe to workshop items from saved web pages
- Process lists of Steam Workshop links from any source
- Automate subscription to large collections of mods/items

## 🚀 Features

- **HTML Link Extraction**: Automatically finds all Steam Workshop URLs in HTML files
- **Duplicate Removal**: Filters out duplicate links to avoid redundant subscriptions
- **Steam-Only Filtering**: Only processes Steam Community Workshop links
- **Browser Automation**: Uses Selenium to automatically navigate and subscribe
- **Progress Tracking**: Shows real-time progress as it processes each item
- **Manual Login**: Secure login process (you handle your own credentials)

## 📋 Prerequisites

Before running this script, you'll need:

1. **Python 3.6+** installed on your system
2. **Firefox browser** (the script uses Firefox WebDriver)
3. **Required Python packages**:
   ```bash
   pip install selenium
   ```
4. **GeckoDriver** for Firefox (Selenium will handle this automatically in most cases)

## 🛠️ Installation

1. **Clone this repository**:
   ```bash
   git clone https://github.com/mvster1/steam-workshop-auto-subscriber
   cd steam-workshop-auto-subscriber
   ```

2. **Install dependencies**:
   ```bash
   pip install selenium
   ```

3. **Ensure Firefox is installed** on your system

## 📖 Usage

### Method 1: Extract URLs from HTML file

1. **Save any webpage** containing Steam Workshop links as an HTML file
   - Right-click on the page → "Save Page As" → Choose "Webpage, Complete"

2. **Run the script**:
   ```bash
   python steam_auto_subscriber.py
   ```

3. **Follow the prompts**:
   ```
   -> do you wish to fetch links from an html file? y
   file path: /path/to/your/saved-page.html
   ```

4. The script will:
   - Extract all Steam Workshop URLs from the HTML
   - Remove duplicates
   - Save filtered URLs to `urls.txt`
   - Show you how many URLs were found and saved

### Method 2: Use existing URLs file

If you already have a `urls.txt` file with Steam Workshop URLs (one per line):

1. **Run the script**:
   ```bash
   python steam_auto_subscriber.py
   ```

2. **Choose option**:
   ```
   -> do you wish to fetch links from an html file? n
   ```

### Automation Process

After URL processing, the script will ask if you want to proceed with automation:

1. **Confirm automation**:
   ```
   -> proceed to automation? y
   ```

2. **Manual login**:
   - Firefox will open to Steam's login page
   - **Log in manually** with your Steam credentials
   - Press Enter in the terminal when login is complete

3. **Automatic subscription**:
   - The script will visit each URL
   - Automatically click the subscribe button
   - Show progress and results for each item
   - Handle errors gracefully if an item fails to subscribe

## 📁 Sample File

The repository includes `samplePage.html` - a Reddit post with a bunch of RimWorld mods that demonstrates how the script processes HTML files containing Steam Workshop links.

## ⚙️ Configuration

### Timing Adjustments

You may need to adjust sleep timers based on your internet speed:

```python
sleep(2)  # Page load wait - increase to 5-10 for slower connections
sleep(1)  # Between subscriptions - increase if you get rate limited
```

### Browser Selection

Currently uses Firefox. To use Chrome instead:

```python
# Change this line:
driver = webdriver.Firefox()

# To this:
driver = webdriver.Chrome()
```

## 📝 File Structure

```
steam-workshop-auto-subscriber/
├── steam_auto_subscriber.py    # Main script
├── samplePage.html            # Sample HTML file for testing
├── urls.txt                   # Generated/used URL list
└── README.md                  # This file
```

## ⚠️ Important Notes

- **Rate Limiting**: Steam may rate limit if you subscribe too quickly. The script includes delays to prevent this.
- **Login Security**: The script doesn't handle your login credentials - you log in manually for security.
- **Browser Dependency**: Requires Firefox to be installed and accessible.
- **Internet Connection**: Needs stable internet for reliable automation.

## 🐛 Troubleshooting

**"Failed to subscribe" errors:**
- Check your internet connection
- Increase sleep delays in the code
- Ensure you're properly logged into Steam
- Some items might be private or removed

**Browser won't open:**
- Ensure Firefox is installed
- Try updating Selenium: `pip install --upgrade selenium`
- Check if GeckoDriver needs manual installation

**No URLs found:**
- Verify the HTML file path is correct
- Check if the page actually contains Steam Workshop links
- Try saving the webpage again with a different method

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for improvements!

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## ⚖️ Disclaimer

This tool is for personal use only. Please respect Steam's Terms of Service and use responsibly. The authors are not responsible for any account issues that may arise from automated interactions with Steam.