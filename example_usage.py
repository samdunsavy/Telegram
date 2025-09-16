#!/usr/bin/env python3
"""
Truecaller API Example Usage
============================

This script demonstrates various ways to use the Truecaller API
and shows different scenarios you might encounter.
"""

import urllib.request
import urllib.parse
import json


def demonstrate_api_structure():
    """Demonstrate the API structure and parameters."""
    
    print("Truecaller API Structure Analysis")
    print("=" * 50)
    
    # API Endpoint
    base_url = "https://search5-noneu.truecaller.com/v2/search"
    print(f"API Endpoint: {base_url}")
    
    # Common Parameters
    params = {
        'q': '1234567890',  # Phone number to search
        'countryCode': 'US',  # Country code
        'type': '4',  # Search type (4 = phone number)
        'locAddr': '',  # Location address (optional)
        'placement': 'SEARCHRESULTS,HISTORY,DETAILS',  # Placement info
        'encoding': 'json'  # Response format
    }
    
    print("\nRequired Parameters:")
    for key, value in params.items():
        print(f"  {key}: {value}")
    
    # Headers typically used
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'application/json',
        'Accept-Language': 'en-US,en;q=0.9',
        'Authorization': 'Bearer YOUR_API_KEY',  # If you have one
        'X-API-Key': 'YOUR_API_KEY'  # Alternative auth method
    }
    
    print("\nCommon Headers:")
    for key, value in headers.items():
        if 'YOUR_API_KEY' in value:
            print(f"  {key}: [REQUIRED - Your API Key]")
        else:
            print(f"  {key}: {value}")


def show_curl_example():
    """Show how to make requests using curl."""
    
    print("\n" + "=" * 50)
    print("CURL Example")
    print("=" * 50)
    
    curl_command = '''curl -X GET "https://search5-noneu.truecaller.com/v2/search?q=1234567890&countryCode=US&type=4&locAddr=&placement=SEARCHRESULTS,HISTORY,DETAILS&encoding=json" \\
  -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36" \\
  -H "Accept: application/json" \\
  -H "Accept-Language: en-US,en;q=0.9" \\
  -H "Authorization: Bearer YOUR_API_KEY" \\
  -H "X-API-Key: YOUR_API_KEY"'''
    
    print(curl_command)


def show_python_requests_example():
    """Show how to use the requests library."""
    
    print("\n" + "=" * 50)
    print("Python Requests Example")
    print("=" * 50)
    
    python_code = '''import requests

# API endpoint
url = "https://search5-noneu.truecaller.com/v2/search"

# Parameters
params = {
    'q': '1234567890',
    'countryCode': 'US',
    'type': '4',
    'locAddr': '',
    'placement': 'SEARCHRESULTS,HISTORY,DETAILS',
    'encoding': 'json'
}

# Headers
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept': 'application/json',
    'Accept-Language': 'en-US,en;q=0.9',
    'Authorization': 'Bearer YOUR_API_KEY',
    'X-API-Key': 'YOUR_API_KEY'
}

# Make request
response = requests.get(url, params=params, headers=headers)

if response.status_code == 200:
    data = response.json()
    print(json.dumps(data, indent=2))
else:
    print(f"Error: {response.status_code}")
    print(response.text)'''
    
    print(python_code)


def show_alternative_libraries():
    """Show alternative libraries for Truecaller integration."""
    
    print("\n" + "=" * 50)
    print("Alternative Libraries")
    print("=" * 50)
    
    print("1. trunofficial:")
    print("   pip install trunofficial")
    print("""
   import trunofficial
   
   # Search for a phone number
   owner = trunofficial.search('2024561111')
   print(f"Name: {owner.name}")
   print(f"Phone: {owner.phone}")
   print(f"Carrier: {owner.carrier}")
   """)
    
    print("\n2. truecallerpy:")
    print("   pip install truecallerpy")
    print("""
   from truecallerpy import search_phonenumber
   
   # Search for a phone number
   result = search_phonenumber('2024561111')
   print(result)
   """)
    
    print("\n⚠️  WARNING: These are unofficial libraries and may:")
    print("   - Violate Truecaller's Terms of Service")
    print("   - Stop working if Truecaller changes their systems")
    print("   - Have limited functionality")
    print("   - Be unreliable")


def show_response_format():
    """Show expected response format."""
    
    print("\n" + "=" * 50)
    print("Expected Response Format")
    print("=" * 50)
    
    sample_response = {
        "data": [
            {
                "phoneNumber": "+1234567890",
                "name": "John Doe",
                "phones": [
                    {
                        "carrier": "Verizon",
                        "countryCode": "US",
                        "type": "MOBILE"
                    }
                ],
                "spamScore": 0,
                "trueScore": 85,
                "addresses": [],
                "internetAddresses": [],
                "badges": []
            }
        ],
        "meta": {
            "totalCount": 1,
            "nextPageToken": None
        }
    }
    
    print("Sample successful response:")
    print(json.dumps(sample_response, indent=2))
    
    print("\nCommon error responses:")
    error_responses = {
        "401_unauthorized": {
            "error": "Unauthorized",
            "message": "API key required or invalid",
            "status_code": 401
        },
        "403_forbidden": {
            "error": "Forbidden",
            "message": "Access denied - API access restricted",
            "status_code": 403
        },
        "400_bad_request": {
            "error": "Bad Request",
            "message": "Invalid parameters or phone number format",
            "status_code": 400
        }
    }
    
    for error_type, error_data in error_responses.items():
        print(f"\n{error_type}:")
        print(json.dumps(error_data, indent=2))


def show_phone_number_formats():
    """Show different phone number formats that can be used."""
    
    print("\n" + "=" * 50)
    print("Phone Number Formats")
    print("=" * 50)
    
    formats = [
        "+1234567890",      # International format with +
        "1234567890",       # 10-digit US number
        "234567890",        # 9-digit (will add country code)
        "+44 20 7946 0958", # UK format
        "+91 98765 43210",  # India format
        "1-234-567-8900",   # US format with dashes
        "(234) 567-8900",   # US format with parentheses
        "234.567.8900"      # US format with dots
    ]
    
    print("Supported phone number formats:")
    for fmt in formats:
        print(f"  {fmt}")
    
    print("\nNote: The API will clean and format the number automatically.")


def main():
    """Main function to demonstrate all examples."""
    
    print("Truecaller API - Complete Usage Guide")
    print("=" * 60)
    
    demonstrate_api_structure()
    show_curl_example()
    show_python_requests_example()
    show_alternative_libraries()
    show_response_format()
    show_phone_number_formats()
    
    print("\n" + "=" * 60)
    print("GETTING STARTED")
    print("=" * 60)
    print("1. Apply for official API access at: https://docs.truecaller.com/")
    print("2. Get your API key after approval")
    print("3. Use the provided scripts with your API key")
    print("4. Respect rate limits and terms of service")
    print("5. Use responsibly and legally")
    
    print("\n" + "=" * 60)
    print("LEGAL DISCLAIMER")
    print("=" * 60)
    print("• This script is for educational purposes only")
    print("• Official API access requires approval from Truecaller")
    print("• Unauthorized use may violate terms of service")
    print("• Respect privacy and data protection laws")
    print("• Use only for legitimate purposes")


if __name__ == "__main__":
    main()