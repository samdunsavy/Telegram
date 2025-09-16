#!/usr/bin/env python3
"""
Truecaller API Script
====================

This script demonstrates how to interact with the Truecaller API for phone number lookups.
It includes both official API methods and alternative approaches.

Note: The official Truecaller API requires authentication and is restricted to approved developers.
"""

import requests
import json
import time
from typing import Dict, Optional, Any
import argparse
import sys


class TruecallerAPI:
    """Truecaller API client for phone number lookups."""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Truecaller API client.
        
        Args:
            api_key: API key for authentication (required for official API)
        """
        self.api_key = api_key
        self.base_url = "https://search5-noneu.truecaller.com/v2"
        self.session = requests.Session()
        
        # Set common headers
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'application/json',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'cross-site',
        })
        
        if self.api_key:
            self.session.headers.update({
                'Authorization': f'Bearer {self.api_key}',
                'X-API-Key': self.api_key
            })
    
    def search_phone_number(self, phone_number: str, country_code: str = "US") -> Dict[str, Any]:
        """
        Search for information about a phone number using the Truecaller API.
        
        Args:
            phone_number: The phone number to search (with or without country code)
            country_code: Country code (default: US)
            
        Returns:
            Dictionary containing the search results
        """
        # Clean and format phone number
        cleaned_number = self._clean_phone_number(phone_number)
        
        # Prepare request parameters
        params = {
            'q': cleaned_number,
            'countryCode': country_code,
            'type': '4',  # Phone number search type
            'locAddr': '',
            'placement': 'SEARCHRESULTS,HISTORY,DETAILS',
            'encoding': 'json'
        }
        
        try:
            response = self.session.get(
                f"{self.base_url}/search",
                params=params,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 401:
                return {
                    'error': 'Unauthorized - API key required or invalid',
                    'status_code': 401,
                    'message': 'Please provide a valid API key for official Truecaller API access'
                }
            elif response.status_code == 403:
                return {
                    'error': 'Forbidden - Access denied',
                    'status_code': 403,
                    'message': 'Access to Truecaller API is restricted to approved developers'
                }
            else:
                return {
                    'error': f'HTTP {response.status_code}',
                    'status_code': response.status_code,
                    'message': response.text
                }
                
        except requests.exceptions.RequestException as e:
            return {
                'error': 'Request failed',
                'message': str(e)
            }
    
    def _clean_phone_number(self, phone_number: str) -> str:
        """Clean and format phone number for API request."""
        # Remove all non-digit characters
        cleaned = ''.join(filter(str.isdigit, phone_number))
        
        # Add country code if not present (assuming US if not specified)
        if len(cleaned) == 10:
            cleaned = '1' + cleaned  # Add US country code
        
        return cleaned
    
    def parse_search_result(self, result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse and format the search result for better readability.
        
        Args:
            result: Raw API response
            
        Returns:
            Formatted result dictionary
        """
        if 'error' in result:
            return result
        
        try:
            # Extract relevant information from the response
            parsed_result = {
                'success': True,
                'phone_number': result.get('data', [{}])[0].get('phoneNumber', 'N/A'),
                'name': result.get('data', [{}])[0].get('name', 'N/A'),
                'carrier': result.get('data', [{}])[0].get('phones', [{}])[0].get('carrier', 'N/A'),
                'country_code': result.get('data', [{}])[0].get('phones', [{}])[0].get('countryCode', 'N/A'),
                'spam_score': result.get('data', [{}])[0].get('spamScore', 'N/A'),
                'true_score': result.get('data', [{}])[0].get('trueScore', 'N/A'),
                'raw_response': result
            }
            
            return parsed_result
            
        except (KeyError, IndexError, TypeError) as e:
            return {
                'success': False,
                'error': 'Failed to parse response',
                'message': str(e),
                'raw_response': result
            }


def alternative_search_methods():
    """
    Demonstrate alternative methods for phone number lookup.
    These use unofficial libraries that may violate Truecaller's ToS.
    """
    print("\n" + "="*60)
    print("ALTERNATIVE METHODS (Use at your own risk)")
    print("="*60)
    
    print("\n1. Using trunofficial library:")
    print("   pip install trunofficial")
    print("""
   import trunofficial
   
   owner = trunofficial.search('2024561111')
   print(owner.name)
   """)
    
    print("\n2. Using truecallerpy library:")
    print("   pip install truecallerpy")
    print("""
   from truecallerpy import search_phonenumber
   
   result = search_phonenumber('2024561111')
   print(result)
   """)


def main():
    """Main function to run the Truecaller API script."""
    parser = argparse.ArgumentParser(description='Truecaller API Phone Number Lookup')
    parser.add_argument('phone_number', help='Phone number to search')
    parser.add_argument('--api-key', help='API key for authentication')
    parser.add_argument('--country-code', default='US', help='Country code (default: US)')
    parser.add_argument('--format', choices=['json', 'pretty'], default='pretty', 
                       help='Output format (default: pretty)')
    parser.add_argument('--show-alternatives', action='store_true', 
                       help='Show alternative methods')
    
    args = parser.parse_args()
    
    # Initialize API client
    api_client = TruecallerAPI(api_key=args.api_key)
    
    print("Truecaller API Phone Number Lookup")
    print("="*40)
    print(f"Searching for: {args.phone_number}")
    print(f"Country Code: {args.country_code}")
    print(f"API Key: {'Provided' if args.api_key else 'Not provided'}")
    print("-" * 40)
    
    # Perform search
    result = api_client.search_phone_number(args.phone_number, args.country_code)
    
    # Parse and display results
    parsed_result = api_client.parse_search_result(result)
    
    if args.format == 'json':
        print(json.dumps(parsed_result, indent=2))
    else:
        if parsed_result.get('success'):
            print("✓ Search successful!")
            print(f"Phone Number: {parsed_result.get('phone_number', 'N/A')}")
            print(f"Name: {parsed_result.get('name', 'N/A')}")
            print(f"Carrier: {parsed_result.get('carrier', 'N/A')}")
            print(f"Country Code: {parsed_result.get('country_code', 'N/A')}")
            print(f"Spam Score: {parsed_result.get('spam_score', 'N/A')}")
            print(f"True Score: {parsed_result.get('true_score', 'N/A')}")
        else:
            print("✗ Search failed!")
            print(f"Error: {parsed_result.get('error', 'Unknown error')}")
            print(f"Message: {parsed_result.get('message', 'No additional information')}")
            
            if 'status_code' in parsed_result:
                print(f"Status Code: {parsed_result['status_code']}")
    
    # Show alternative methods if requested
    if args.show_alternatives:
        alternative_search_methods()
    
    # Additional information
    print("\n" + "="*60)
    print("IMPORTANT NOTES:")
    print("="*60)
    print("• The official Truecaller API requires authentication and approval")
    print("• Access is restricted to selected developers only")
    print("• Alternative methods may violate Truecaller's Terms of Service")
    print("• Use this script responsibly and in compliance with applicable laws")
    print("• For official access, apply through Truecaller's developer portal")


if __name__ == "__main__":
    main()