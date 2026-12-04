"23409212300": {
                "type": "laser",
                "deductible": 350000,
            },
            "23283558500": {
                "type": "laser",
                "deductible": 350000,
            },
        },
    },
    "2025": {
        "company": "Liberty Communications of PR",
        "deductible": 200000,
        "maximum_liability": 800000,
        "covered_benefits": ["MED", "RX"],
        "member_rules": {
            "23277353200": {
                "type": "excluded",
            },
            "23270105604": {
                "type": "excluded",
            },
        },
    },
    "2026": {
        "company": "Liberty Communications of PR",
        "deductible": 200000,
        "maximum_liability": 800000,
        "covered_benefits": ["MED", "RX"],
        "member_rules": {
            "23270105604": {
                "type": "laser",
                "deductible": 400000,
            },
            "23378173801": {
                "type": "laser",
                "deductible": 250000,
            },
            "23282225204": {
                "type": "laser",
                "deductible": 300000,
            },
            "23409521000": {
                "type": "laser",
                "deductible": 250000,
            },
            "23277673401": {
                "type": "laser",
                "deductible": 300000,
            },
            "23270857301": {
                "type": "laser",
                "deductible": 300000,
            },
        },
    },
}


for group in (
    "750123",
    "750124",
    "750125",
    "711205",
):
    CONTRACTS[group] = deepcopy(
        LIBERTY_YEARS
    )


def get_contract(
    group_number: str,
    policy_year: str,
) -> dict[str, Any]:
    group_number = str(
        group_number
    ).strip()

    policy_year = str(
        policy_year
    ).strip()

    if group_number.endswith(".0"):
        group_number = group_number[:-2]

    if group_number not in CONTRACTS:
        raise KeyError(
            f"Group {group_number} is not in the contract catalog."
        )

    if policy_year not in CONTRACTS[group_number]:
        available = (
            ", ".join(
                sorted(CONTRACTS[group_number])
            )
            or "none"
        )

        raise KeyError(
            f"Policy year {policy_year} is not configured "
            f"for group {group_number}. "
            f"Available years: {available}."
        )

    contract = deepcopy(
        CONTRACTS[group_number][policy_year]
    )

    contract["group_number"] = group_number
    contract["policy_year"] = policy_year

    return contract
