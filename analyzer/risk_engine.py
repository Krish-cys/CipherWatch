def assess_risk(algorithm):

    if algorithm == "RSA":
        return "HIGH"

    elif algorithm == "ECC":
        return "HIGH"

    else:
        return "LOW"
