import os

PATTERNS = {

    "RSA": "HIGH",
    "ECC": "HIGH",
    "ECDSA": "HIGH",
    "SHA1": "MEDIUM",
    "MD5": "HIGH",
    "DiffieHellman": "HIGH"
}


def scan_directory(folder_path):

    findings = []

    print("\nStarting Scan")

    for root, dirs, files in os.walk(folder_path):

        print("\nDirectory:", root)

        for file in files:

            print("File Found:", file)

            full_path = os.path.join(
                root,
                file
            )

            extensions = (
                ".py",
                ".java",
                ".js",
                ".cpp",
                ".c",
                ".txt",
                ".json",
                ".xml"
            )

            if file.lower().endswith(
                extensions
            ):

                try:

                    with open(
                        full_path,
                        "r",
                        encoding="utf-8",
                        errors="ignore"
                    ) as f:

                        content = f.read()

                        for keyword in PATTERNS:

                            if keyword.lower() in content.lower():

                                print(
                                    f"FOUND {keyword} IN {file}"
                                )

                                findings.append({

                                    "file": file,

                                    "algorithm":
                                    keyword,

                                    "risk":
                                    PATTERNS[keyword]
                                })

                except Exception as e:

                    print(
                        "Read Error:",
                        e
                    )

    print(
        "\nTotal Findings:",
        len(findings)
    )

    return findings
