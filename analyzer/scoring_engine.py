def calculate_score(findings):

    score = 100

    penalties = {

        "RSA": 20,
        "ECC": 15,
        "ECDSA": 15,
        "SHA1": 10,
        "MD5": 20,
        "DiffieHellman": 15
    }

    for item in findings:

        algo = item["algorithm"]

        score -= penalties.get(
            algo,
            0
        )

    if score < 0:
        score = 0

    return score
