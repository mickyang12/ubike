# UBike Scraper - Config Import Error Fix

## Problem

You may encounter this error when trying to import from a file named `config.py`:

```
ImportError: cannot import name 'DB_CONFIG' from 'config' (c:\users\admin\appdata\local\programs\python\python37\lib\site-packages\config\__init__.py)
```

This happens because Python is importing from a system-installed `config` package instead of your local `config.py` file.

## Solution

The config file has been renamed from `config.py` to `ubike_config.py` to avoid naming conflicts with system packages.

### What Changed

**Before (causing error):**
```python
from config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG
```

**After (fixed):**
```python
from ubike_config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG
```

## Files

- `ubike_config.py` - Configuration file (renamed from `config.py`)
- `ubike_scraper.py` - Main scraper script with correct imports

## Setup

1. Update your local code to use the new import:
   ```python
   from ubike_config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG
   ```

2. If you have a local `config.py` file, rename it to `ubike_config.py`

3. Update all import statements in your Python files

## Configuration

Edit `ubike_config.py` to set your:
- Database credentials (DB_CONFIG)
- API URLs (URL_TEMPLATES)
- Scraper settings (SCRAPER_CONFIG)
- Logging preferences (LOG_CONFIG)

## Why This Happens

Python searches for modules in this order:
1. Built-in modules
2. Current directory
3. PYTHONPATH directories
4. Site-packages (installed packages)

If you have a package named `config` installed (via pip), Python may import it instead of your local `config.py`, especially if you're running the code from a different directory or in a Jupyter notebook.

## Alternative Solutions

If you prefer to keep the name `config.py`, you can:

1. **Use relative imports** (if your code is in a package):
   ```python
   from .config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG
   ```

2. **Add the directory to sys.path** (not recommended):
   ```python
   import sys
   import os
   sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
   from config import DB_CONFIG, URL_TEMPLATES, SCRAPER_CONFIG, LOG_CONFIG
   ```

3. **Uninstall the conflicting package** (if not needed):
   ```bash
   pip uninstall config
   ```

## Recommended Approach

Using a more specific name like `ubike_config.py` is the cleanest solution as it:
- Avoids naming conflicts with system packages
- Makes the code more maintainable
- Clearly indicates the configuration's purpose
- Works reliably in all Python environments
