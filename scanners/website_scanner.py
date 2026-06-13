import socket
import ssl


def get_certificate(hostname):

    context = ssl.create_default_context()

    with socket.create_connection((hostname, 443)) as sock:

        with context.wrap_socket(
            sock,
            server_hostname=hostname
        ) as ssock:

            cert = ssock.getpeercert()

            return {
                "tls_version": ssock.version(),
                "certificate": cert
            }
