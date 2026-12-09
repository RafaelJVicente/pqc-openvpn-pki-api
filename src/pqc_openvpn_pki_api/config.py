from ipaddress import IPv4Network
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="PQC_VPN_",
        env_file=".env",
        extra="ignore",
        frozen=True,
    )

    app_name: str = "PQC OpenVPN PKI API"
    environment: Literal["development", "testing", "production"] = "development"

    debug: bool = False

    # PKI configuration
    pki_directory: Path = Path("/var/lib/pqc-openvpn-pki/pki")
    openssl_binary: Path = Path("/usr/bin/openssl")

    signature_algorithm: Literal[
        "ML-DSA-44",
        "ML-DSA-65",
        "ML-DSA-87",
    ] = "ML-DSA-65"

    certificate_validity_days: int = Field(
        default=90,
        ge=1,
        le=365,
    )

    crl_validity_days: int = Field(
        default=7,
        ge=1,
        le=30,
    )

    # OpenVPN configuration
    openvpn_binary: Path = Path("/usr/sbin/openvpn")
    ccd_directory: Path = Path("/etc/openvpn/server/ccd")
    vpn_network: IPv4Network = IPv4Network("10.80.0.0/24")

    tls_group: Literal["X25519MLKEM768"] = "X25519MLKEM768"
