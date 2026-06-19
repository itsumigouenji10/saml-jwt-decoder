# SAML Assertion Decoder

A small Python project to understand what a SAML response actually contains, built by decoding one by hand and reading the identity straight out of the XML. It uses only the standard library, the same approach as a companion project that decodes OIDC JWTs, so the two can be compared side by side.

SAML is the protocol behind a large amount of enterprise single sign-on, especially with older applications. This project breaks a SAML response down to show how identity is carried and why an application can trust it.

## What the script does

`decode_saml.py` takes a base64-encoded SAML response and:

1. Base64-decodes the whole blob. Unlike a JWT, a SAML response is not split into parts on a delimiter. It is a single XML document, so there is nothing to split.
2. Decodes the bytes to a UTF-8 string to get the raw XML.
3. Pretty-prints the XML so the structure is readable instead of one long line.

## What the XML contains

A decoded SAML response looks like this (formatted):

```xml
<samlp:Response>
  <saml:Assertion>
    <saml:Issuer>https://your-org.okta.com</saml:Issuer>
    <ds:Signature>
      <ds:SignedInfo>
        <ds:SignatureMethod Algorithm="rsa-sha256"/>
      </ds:SignedInfo>
      <ds:SignatureValue>MIICabc123xyz...</ds:SignatureValue>
    </ds:Signature>
    <saml:Subject>
      <saml:NameID>anisha@org.com</saml:NameID>
    </saml:Subject>
  </saml:Assertion>
</samlp:Response>
```

The pieces that matter:

- `<saml:Issuer>` identifies who issued the assertion, the identity provider. This is the SAML equivalent of the `iss` claim in a JWT.
- `<saml:NameID>` is the user identity, the equivalent of the `sub` claim in a JWT.
- `<saml:Attribute>` entries carry additional details such as first name or group membership, equivalent to the other claims in a JWT payload.
- `<ds:Signature>` is what makes the assertion trustworthy.

## Why the signature is the whole point

The first sample worked through during this project was an unsigned assertion, and that turned out to be the most useful thing to look at, because it shows what is missing.

An unsigned assertion is just plain XML stating an identity. It could say `anisha@org.com` is in the `Employees` group, but anyone could open that XML and change `Employees` to `Admins`, or change the NameID to a different user entirely. Without a signature there is no integrity and no authenticity. It is a claim with no proof.

The `<ds:Signature>` block is what fixes this. It contains a `SignatureValue` produced with a key only the issuer holds, so the receiving application can confirm two things: that the assertion was not tampered with, and that it genuinely came from the stated issuer.

This is the same trust model as an OIDC JWT. The only difference is the format. SAML signs an XML document, OIDC signs a JSON token.

## The signing algorithm

The `SignatureMethod` in the sample is:

```xml
<ds:SignatureMethod Algorithm="rsa-sha256"/>
```

`rsa-sha256` is RSA with SHA256, which is asymmetric. The issuer signs with a private key and the application verifies with the issuer's public key, exchanged up front through metadata. The application can verify but can never forge. This is the XML equivalent of `RS256` in a JWT, the same mechanism under a different name.

## How SAML compares to OIDC

| | SAML | OIDC |
|---|---|---|
| Format | Signed XML (assertion) | Signed JSON (JWT) |
| Identity field | `NameID` | `sub` claim |
| Issuer field | `Issuer` element | `iss` claim |
| Trust | XML signature, verified with issuer's X.509 cert | JWT signature, verified with issuer's public key |
| Common algorithm | rsa-sha256 | RS256 |
| Typical use | Enterprise SSO, legacy apps | Modern web, mobile, APIs |

Both solve the same problem: let a user prove who they are to an application without the application ever seeing the password. The application trusts the identity provider, the identity provider vouches for the user with a signed statement, and the application verifies the signature and reads the identity from inside.

## The SAML flow in short

1. The user tries to access an application (the Service Provider).
2. The application builds a SAML AuthnRequest in XML and redirects the browser to the identity provider (Okta).
3. The identity provider authenticates the user with password and MFA. The application never sees the password.
4. The identity provider builds a signed assertion and POSTs it back to the application's Assertion Consumer Service URL.
5. The application verifies the signature against the issuer's certificate, checks the issuer, audience, and validity window, then reads the NameID and attributes and creates the session.

## Running it

```bash
python decode_saml.py
```

The output is the decoded SAML response, formatted so the Issuer, Signature, NameID, and attributes are easy to read.

## Notes

Python 3.12, standard library only (`base64`, `xml.dom.minidom`). The lack of dependencies is deliberate, since the aim was to understand the mechanics rather than abstract them behind a library.

This is part of a broader hands-on study of identity and access management. A separate repository covers OIDC, decoding a JWT to show the same trust model using JSON instead of XML.
