import pytest

from ocha_mailchimp.mailchimp_api import filter_members_with_all_interests

REQUIRED_IDS = ("indicator_a", "indicator_b")


@pytest.mark.parametrize(
    ("interests", "is_included"),
    [
        ({"indicator_a": True, "indicator_b": True}, True),
        ({"indicator_a": True, "indicator_b": False}, False),
        ({"indicator_a": True}, False),
        ({"indicator_a": True, "indicator_b": True, "country": False}, True),
        ({}, False),
    ],
)
def test_filter_members_with_all_interests(
    interests: dict[str, bool], is_included: bool
) -> None:
    """Only members holding every required interest are returned."""
    members = [{"email_address": "member@example.org", "interests": interests}]

    emails = filter_members_with_all_interests(members, REQUIRED_IDS)

    assert emails == (["member@example.org"] if is_included else [])


def test_filter_members_with_all_interests_accepts_single_pass_iterable() -> (
    None
):
    """A generator of interest ids is applied to every member."""
    members = [
        {"email_address": f"member{index}@example.org", "interests": interests}
        for index, interests in enumerate(
            [
                {"indicator_a": True, "indicator_b": True},
                {"indicator_a": False, "indicator_b": True},
                {"indicator_a": True, "indicator_b": True},
            ]
        )
    ]

    emails = filter_members_with_all_interests(
        members, (interest_id for interest_id in REQUIRED_IDS)
    )

    assert emails == ["member0@example.org", "member2@example.org"]
