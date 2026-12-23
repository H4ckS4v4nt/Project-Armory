
DORK_CATALOGS = {
    "information_discovery": [
        'site:{domain} intext:"confidential"',
        'site:{domain} ext:env',
        'site:{domain} ext:config',
    ],

    "web_parameters": [
        'site:{domain} inurl:search',
        'site:{domain} inurl:q',
    ],

    "all": None,
}


def build_dorks(
    catalog: str,
    domain: str,
    extra: list[str] | None = None
) -> list[str]:

    # Validate domain
    if not domain or not domain.strip():
        raise ValueError("Domain cannot be empty")

    # Validate catalog
    if catalog not in DORK_CATALOGS:
        raise ValueError(f"Unknown catalog: {catalog}")

    # Retrieve dorks
    if catalog == "all":
        dorks = [
            d
            for category, entries in DORK_CATALOGS.items()
            if category != "all"
            for d in entries
        ]
    else:
        dorks = list(DORK_CATALOGS[catalog])

    # Add custom dorks
    if extra:
        dorks.extend(extra)

    # Format domain placeholders
    formatted = [
        d.format(domain=domain)
        for d in dorks
    ]

    # Remove duplicates while preserving order
    return list(dict.fromkeys(formatted))
