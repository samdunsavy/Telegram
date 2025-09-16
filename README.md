# Truecaller API Script

This script demonstrates how to interact with the Truecaller API for phone number lookups.

## Overview

The Truecaller API allows you to search for information about phone numbers, including:
- Owner's name
- Carrier information
- Spam scores
- Country code details

## Important Notes

⚠️ **The official Truecaller API requires authentication and is restricted to approved developers only.**

- You need to apply for API access through Truecaller's developer portal
- Access is not available to telemarketing companies
- You must adhere to the API License Addendum

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python truecaller_api_script.py <phone_number>
```

### With API Key

```bash
python truecaller_api_script.py <phone_number> --api-key YOUR_API_KEY
```

### With Country Code

```bash
python truecaller_api_script.py <phone_number> --country-code US
```

### JSON Output

```bash
python truecaller_api_script.py <phone_number> --format json
```

### Show Alternative Methods

```bash
python truecaller_api_script.py <phone_number> --show-alternatives
```

## Examples

```bash
# Search for a US phone number
python truecaller_api_script.py "+1234567890"

# Search with specific country code
python truecaller_api_script.py "1234567890" --country-code US

# Get JSON output
python truecaller_api_script.py "+1234567890" --format json

# Show alternative methods
python truecaller_api_script.py "+1234567890" --show-alternatives
```

## API Endpoint

The script uses the Truecaller API endpoint:
```
https://search5-noneu.truecaller.com/v2/search
```

## Parameters

- `q`: Phone number to search
- `countryCode`: Country code (e.g., US, IN, GB)
- `type`: Search type (4 for phone number)
- `locAddr`: Location address (optional)
- `placement`: Placement information
- `encoding`: Response encoding (json)

## Response Format

The API returns information including:
- Phone number
- Owner's name
- Carrier information
- Spam score
- True score
- Country code

## Alternative Methods

The script also demonstrates alternative methods using unofficial libraries:

### trunofficial
```bash
pip install trunofficial
```

```python
import trunofficial

owner = trunofficial.search('2024561111')
print(owner.name)
```

### truecallerpy
```bash
pip install truecallerpy
```

```python
from truecallerpy import search_phonenumber

result = search_phonenumber('2024561111')
print(result)
```

⚠️ **Warning**: These alternative methods may violate Truecaller's Terms of Service and could stop working if Truecaller changes their systems.

## Error Handling

The script handles various error scenarios:
- Unauthorized access (401)
- Forbidden access (403)
- Network errors
- Invalid responses

## Legal and Ethical Considerations

- Only use this script for legitimate purposes
- Respect privacy and data protection laws
- Do not use for spam or harassment
- Consider the legal implications in your jurisdiction
- Use official API access when possible

## Getting Official API Access

To get official access to the Truecaller API:

1. Visit [Truecaller's developer portal](https://docs.truecaller.com/)
2. Apply for API access
3. Provide your use case and business information
4. Wait for approval
5. Sign the API License Addendum
6. Receive your API key

## Support

For issues with the official API, contact Truecaller support through their developer portal.

For issues with this script, please check the error messages and ensure you have the required permissions.