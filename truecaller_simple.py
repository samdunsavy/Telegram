#!/usr/bin/env python3
"""
Simple Truecaller API Script (No External Dependencies)
======================================================

This is a simplified version that demonstrates the API structure without requiring
external dependencies. It shows how the Truecaller API works and what parameters
are needed.
"""

import urllib.request
import urllib.parse
import json
import sys


def search_phone_number(phone_number, country_code="US", api_key=None):
    """
    Search for information about a phone number using the Truecaller API.
    
    Args:
        phone_number: The phone number to search
        country_code: Country code (default: US)
        api_key: API key for authentication (optional)
        
    Returns:
        Dictionary containing the search results or error information
    """
    
    # Clean and format phone number
    cleaned_number = ''.join(filter(str.isdigit, phone_number))
    if len(cleaned_number) == 10:
        cleaned_number = '1' + cleaned_number  # Add US country code
    
    # API endpoint
    base_url = "https://search5-noneu.truecaller.com/v2/search"
    
    # Prepare request parameters
    params = {
        'q': cleaned_number,
        'countryCode': country_code,
        'type': '4',  # Phone number search type
        'locAddr': '',
        'placement': 'SEARCHRESULTS,HISTORY,DETAILS',
        'encoding': 'json'
    }
    
    # Build URL with parameters
    url = base_url + '?' + urllib.parse.urlencode(params)
    
    # Prepare headers
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'application/json',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'cross-site',
    }
    
    if api_key:
        headers['Authorization'] = f'Bearer {api_key}'
        headers['X-API-Key'] = api_key
    
    try:
        # Create request
        req = urllib.request.Request(url, headers=headers)
        
        # Make request
        with urllib.request.urlopen(req, timeout=30) as response:
            data = response.read()
            result = json.loads(data.decode('utf-8'))
            return result
            
    except urllib.error.HTTPError as e:
        if e.code == 401:
            return {
                'error': 'Unauthorized - API key required or invalid',
                'status_code': 401,
                'message': 'Please provide a valid API key for official Truecaller API access'
            }
        elif e.code == 403:
            return {
                'error': 'Forbidden - Access denied',
                'status_code': 403,
                'message': 'Access to Truecaller API is restricted to approved developers'
            }
        else:
            try:
                error_message = e.read().decode('utf-8')
            except:
                error_message = 'Unable to decode error message'
            return {
                'error': f'HTTP {e.code}',
                'status_code': e.code,
                'message': error_message
            }
            
    except Exception as e:
        return {
            'error': 'Request failed',
            'message': str(e)
        }


def main():
    """Main function to demonstrate the Truecaller API usage."""
    
    if len(sys.argv) < 2:
        print("Usage: python3 truecaller_simple.py <phone_number> [country_code] [api_key]")
        print("Example: python3 truecaller_simple.py +1234567890 US")
        print("Example: python3 truecaller_simple.py 1234567890 US your_api_key")
        sys.exit(1)
    
    phone_number = sys.argv[1]
    country_code = sys.argv[2] if len(sys.argv) > 2 else "US"
    api_key = sys.argv[3] if len(sys.argv) > 3 else None
    
    print("Truecaller API Phone Number Lookup")
    print("=" * 40)
    print(f"Searching for: {phone_number}")
    print(f"Country Code: {country_code}")
    print(f"API Key: {'Provided' if api_key else 'Not provided'}")
    print("-" * 40)
    
    # Perform search
    result = search_phone_number(phone_number, country_code, api_key)
    
    # Display results
    if 'error' in result:
        print("✗ Search failed!")
        print(f"Error: {result.get('error', 'Unknown error')}")
        print(f"Message: {result.get('message', 'No additional information')}")
        if 'status_code' in result:
            print(f"Status Code: {result['status_code']}")
    else:
        print("✓ Search successful!")
        print("Raw Response:")
        print(json.dumps(result, indent=2))
    
    print("\n" + "=" * 60)
    print("IMPORTANT NOTES:")
    print("=" * 60)
    print("• The official Truecaller API requires authentication and approval")
    print("• Access is restricted to selected developers only")
    print("• For official access, apply through Truecaller's developer portal")
    print("• Use this script responsibly and in compliance with applicable laws")


if __name__ == "__main__":
    main()