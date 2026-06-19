import base64
from xml.dom import minidom

# A SAML Response is a single XML document, base64-encoded. Unlike a JWT
# (header.payload.signature, split on dots), there is nothing to split here:
# decode the whole blob and you get the XML back.
#
# This is a sample signed assertion. The signature value is illustrative,
# not a real valid signature, but the structure matches a real one.
saml_response = "PHNhbWxwOlJlc3BvbnNlIHhtbG5zOnNhbWxwPSJ1cm46b2FzaXM6bmFtZXM6dGM6U0FNTDoyLjA6cHJvdG9jb2wiPjxzYW1sOkFzc2VydGlvbiB4bWxuczpzYW1sPSJ1cm46b2FzaXM6bmFtZXM6dGM6U0FNTDoyLjA6YXNzZXJ0aW9uIj48c2FtbDpJc3N1ZXI+aHR0cHM6Ly95b3VyLW9yZy5va3RhLmNvbTwvc2FtbDpJc3N1ZXI+PGRzOlNpZ25hdHVyZSB4bWxuczpkcz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC8wOS94bWxkc2lnIyI+PGRzOlNpZ25lZEluZm8+PGRzOlNpZ25hdHVyZU1ldGhvZCBBbGdvcml0aG09InJzYS1zaGEyNTYiLz48L2RzOlNpZ25lZEluZm8+PGRzOlNpZ25hdHVyZVZhbHVlPk1JSUNhYmMxMjN4eXpTSUdORURISEFTSGZha2VWQUxVRT09PC9kczpTaWduYXR1cmVWYWx1ZT48L2RzOlNpZ25hdHVyZT48c2FtbDpTdWJqZWN0PjxzYW1sOk5hbWVJRD5hbmlzaGFAb3JnLmNvbTwvc2FtbDpOYW1lSUQ+PC9zYW1sOlN1YmplY3Q+PC9zYW1sOkFzc2VydGlvbj48L3NhbWxwOlJlc3BvbnNlPg=="


def decode_saml(encoded):
    """Base64-decode a SAML Response and return the XML as a string."""
    xml_bytes = base64.b64decode(encoded)
    return xml_bytes.decode("utf-8")


def pretty(xml_string):
    """Format the XML with indentation so the structure is readable."""
    return minidom.parseString(xml_string).toprettyxml(indent="  ")


xml = decode_saml(saml_response)

print(pretty(xml))