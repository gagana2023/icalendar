"""Test that vBinary round-trips a real-world non-UTF-8 BINARY attachment.

See https://github.com/collective/icalendar/issues/1549 and the example
verification in https://github.com/collective/icalendar/pull/1356#issuecomment-4938460560
"""

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def test_attach_bytes_starts_with_png_signature(calendars):
    """The ATTACH property's bytes decode losslessly to the original PNG.

    Before PR #1356, ``vBinary`` coerced the decoded bytes through Unicode,
    corrupting non-UTF-8 binary payloads such as this PNG image.
    """
    calendar = calendars.issue_1549_attach_binary_example
    event = calendar.subcomponents[0]
    attach = event["ATTACH"]

    assert attach.bytes[:8] == PNG_SIGNATURE


def test_attach_params_are_preserved(calendars):
    """The ATTACH property still exposes its original parameters."""
    calendar = calendars.issue_1549_attach_binary_example
    event = calendar.subcomponents[0]
    attach = event["ATTACH"]

    assert attach.params["VALUE"] == "BINARY"
    assert attach.params["ENCODING"] == "BASE64"
    assert attach.params["X-FILENAME"] == "image.png"
