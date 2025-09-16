#!/usr/bin/env python3
import argparse
import asyncio
import json
import os
import sys
from typing import Any, Dict, Optional


INSTALLATION_STORE_PATH = os.path.join(os.path.dirname(__file__), "installation_ids.json")


def load_installation_store() -> Dict[str, Any]:
    if not os.path.exists(INSTALLATION_STORE_PATH):
        return {}
    try:
        with open(INSTALLATION_STORE_PATH, "r", encoding="utf-8") as file_handle:
            return json.load(file_handle)
    except Exception:
        return {}


def save_installation_store(store: Dict[str, Any]) -> None:
    with open(INSTALLATION_STORE_PATH, "w", encoding="utf-8") as file_handle:
        json.dump(store, file_handle, indent=2, ensure_ascii=False)


def make_store_key(phone_number: str, country_code: str) -> str:
    return f"{country_code}:{phone_number}"


def print_json(data: Any) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False))


def require_dependency() -> None:
    try:
        import truecallerpy  # noqa: F401
    except Exception as exc:
        sys.stderr.write(
            "truecallerpy is required. Please run: pip install -r requirements.txt\n"
        )
        raise SystemExit(1) from exc


async def async_send_otp(phone_number: str, country_code: str) -> Dict[str, Any]:
    # Lazy import to keep startup fast when only showing help
    from truecallerpy import send_otp  # type: ignore

    response: Dict[str, Any] = await send_otp(phone_number, country_code)
    return response


async def async_verify_otp(
    phone_number: str, country_code: str, request_id: str, otp: str
) -> Dict[str, Any]:
    from truecallerpy import verify_otp  # type: ignore

    response: Dict[str, Any] = await verify_otp(phone_number, country_code, request_id, otp)
    return response


async def async_search(phone_number: str, country_code: str, installation_id: str) -> Dict[str, Any]:
    from truecallerpy import search_phonenumber  # type: ignore

    response: Dict[str, Any] = await search_phonenumber(phone_number, country_code, installation_id)
    return response


def cmd_send_otp(args: argparse.Namespace) -> None:
    require_dependency()
    response = asyncio.run(async_send_otp(args.phone, args.country))
    print_json(response)


def cmd_verify_otp(args: argparse.Namespace) -> None:
    require_dependency()
    response = asyncio.run(
        async_verify_otp(args.phone, args.country, args.request_id, args.otp)
    )

    # Persist installationId if present
    installation_id: Optional[str] = None
    if isinstance(response, dict):
        installation_id = (
            response.get("installationId")
            or response.get("installation_id")
            or response.get("installationIdToken")
        )

    if installation_id:
        store = load_installation_store()
        key = make_store_key(args.phone, args.country)
        store[key] = {"installationId": installation_id}
        save_installation_store(store)

    print_json(response)


def cmd_search(args: argparse.Namespace) -> None:
    require_dependency()
    installation_id = args.installation_id

    # If not provided, try to read from store
    if not installation_id:
        store = load_installation_store()
        key = make_store_key(args.phone, args.country)
        cached: Optional[Dict[str, Any]] = store.get(key) if isinstance(store, dict) else None
        if cached:
            installation_id = cached.get("installationId") or cached.get("installation_id")

    if not installation_id:
        sys.stderr.write(
            "Missing installation ID. Provide --installation-id or run verify-otp first.\n"
        )
        raise SystemExit(2)

    response = asyncio.run(async_search(args.phone, args.country, installation_id))
    print_json(response)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Truecaller CLI (unofficial). Supports sending OTP, verifying OTP to obtain "
            "installationId, and searching a phone number."
        )
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # send-otp
    parser_send = subparsers.add_parser("send-otp", help="Send OTP to your own phone number")
    parser_send.add_argument("--phone", required=True, help="Your phone number in international or local format")
    parser_send.add_argument("--country", required=True, help="ISO-2 country code, e.g., IN, US")
    parser_send.set_defaults(func=cmd_send_otp)

    # verify-otp
    parser_verify = subparsers.add_parser(
        "verify-otp", help="Verify OTP to obtain installationId and cache it locally"
    )
    parser_verify.add_argument("--phone", required=True, help="Your phone number used for OTP")
    parser_verify.add_argument("--country", required=True, help="ISO-2 country code, e.g., IN, US")
    parser_verify.add_argument("--request-id", required=True, help="requestId returned by send-otp")
    parser_verify.add_argument("--otp", required=True, help="OTP received on your phone")
    parser_verify.set_defaults(func=cmd_verify_otp)

    # search
    parser_search = subparsers.add_parser(
        "search", help="Search information for a phone number (requires installationId)"
    )
    parser_search.add_argument("--phone", required=True, help="Target phone number to search")
    parser_search.add_argument("--country", required=True, help="ISO-2 country code for the target number")
    parser_search.add_argument(
        "--installation-id",
        required=False,
        default=None,
        help=(
            "installationId to authenticate the search. If omitted, the tool attempts to use "
            "a cached value saved by verify-otp for the provided phone and country."
        ),
    )
    parser_search.set_defaults(func=cmd_search)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

