import ssl
import socket

from cryptography import x509
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric import ec


def analyze_certificate(hostname):

    pem_cert = ssl.get_server_certificate(
        (hostname, 443)
    )

    cert = x509.load_pem_x509_certificate(
        pem_cert.encode(),
        default_backend()
    )

    public_key = cert.public_key()

    algorithm = "Unknown"
    key_size = "Unknown"

    if isinstance(public_key, rsa.RSAPublicKey):
        algorithm = "RSA"
        key_size = public_key.key_size

    elif isinstance(public_key, ec.EllipticCurvePublicKey):
        algorithm = "ECC"
        key_size = public_key.key_size

    return {
        "algorithm": algorithm,
        "key_size": key_size
    }
