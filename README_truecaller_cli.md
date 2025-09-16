### Truecaller CLI (unofficial)

This small CLI uses a community library to interact with Truecaller using an OTP-based flow. It can:

- Send OTP to your own number
- Verify OTP to obtain an `installationId` and cache it
- Search a target phone number using the `installationId`

Note: This relies on an unofficial library and may break anytime. Ensure your usage complies with Truecaller's Terms and local laws. For production or commercial use, apply for official API access through Truecaller.

### Setup

1) Create a virtualenv (recommended) and install requirements:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

2) Show help:

```bash
python truecaller_cli.py -h
```

### Usage

1) Send OTP to your own number (replace with your number and country code):

```bash
python truecaller_cli.py send-otp --phone "+911234567890" --country IN
```

This returns a JSON containing a `requestId`.

2) Verify the OTP:

```bash
python truecaller_cli.py verify-otp --phone "+911234567890" --country IN --request-id "<REQUEST_ID>" --otp "123456"
```

If successful, this stores your `installationId` in `installation_ids.json` for your number and country.

3) Search a target phone number:

```bash
python truecaller_cli.py search --phone "+911112223334" --country IN
```

If you want to use a specific `installationId` directly:

```bash
python truecaller_cli.py search --phone "+911112223334" --country IN --installation-id "<INSTALLATION_ID>"
```

### Legal and ethical considerations

- This script uses an unofficial method; it may violate Truecaller's terms and can stop working at any time.
- Use only on numbers you have legitimate interest in and comply with privacy regulations.
- For official integrations and long-term reliability, apply for access to the Truecaller API/SDK.

