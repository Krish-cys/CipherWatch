def get_recommendation(algorithm):

    mapping = {

        "RSA":
        "Migrate to CRYSTALS-Kyber",

        "ECC":
        "Migrate to CRYSTALS-Kyber",

        "ECDSA":
        "Use CRYSTALS-Dilithium",

        "SHA1":
        "Use SHA3",

        "MD5":
        "Use SHA3"
    }

    return mapping.get(
        algorithm,
        "No recommendation"
    )
