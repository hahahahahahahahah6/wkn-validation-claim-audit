# Security identifier claim audit

An offline audit of documented German securities identifier claims against Python source. It reads root README and Markdown files under docs, excludes fenced blocks, and treats inline code as prose. It parses Python without executing it. Results are static hints and need human review.

## Install and use

```sh
python3 -m pip install wkn-validation-claim-audit
wkn-validation-claim-audit audit . --json
python3 -m wkn_validation_claim_audit audit . --fail-on medium --ignore examples
wkn-validation-claim-audit --version
```

Use repeatable `--ignore` path prefixes, `--verbose` for counts, and `--json` for machine-readable results. Exit status is 0 for a pass or findings below the threshold, 2 for findings at or above the threshold, and 1 for usage or I/O errors. The default threshold is high.

Positive claims without production evidence produce a high finding, or a medium finding when evidence occurs only in tests. Negative claims contradicted by production evidence produce a high finding. The identifiers are:

```
documented-wkn-validation-claim-false
documented-no-wkn-validation-claim-false
```

Python files in fixtures, docs and examples do not provide evidence; tests are tracked separately. Imports, local shadows and aliases are resolved within a module. Syntax errors provide no evidence. The scanner does not follow symlinks or use the network.

## Matched phrases

```
validate wkn
validates wkn
validating wkn
wkn validation
wkn validations
wkn validator
wkn validation check
validate wkn number
validates wkn number
validating wkn number
wkn number validation
wkn number validator
wkn number check
check wkn number
verify wkn number
wkn number verification
wkn check
check wkn
checks wkn
checking wkn
wkn checker
verify wkn
verifies wkn
verifying wkn
wkn verification
wkn is valid
wkn is invalid
valid wkn
invalid wkn
wkn validity
wkn format validation
validate wkn format
wkn length validation
wkn character validation
is valid wkn
is wkn valid
wkn validation library
wkn validation function
wkn validation tool
wkn number is valid
valid wkn number
invalid wkn number
wkn number validity
validate wkn number format
wkn number format validation
wkn number validation check
checks wkn number
checking wkn number
verifies wkn number
verifying wkn number
no wkn validation
does not validate wkn
no wkn validator
no wkn validation check
does not support wkn validation
without wkn validation
wkn validation not supported
wkn validation not available
cannot validate wkn
cannot check wkn
does not check wkn
no wkn check
does not verify wkn
no wkn verification
wkn validation not implemented
does not validate wkn format
does not check wkn number
no wkn number validation
does not validate wkn number
no wkn number check
does not verify wkn number
no wkn number verification
does not validate wkn number format
cannot validate wkn number
```

```
wkn
wkn number
security identifier
german securities identifier
wertpapierkennnummer
check digit
isin
```

## Differentiation

This audit does not cover these neighbouring capabilities:

  - checking whether input is checked at all (the generic validation family)
  - checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
  - checking whether a version string is a well-formed semantic version (the semver-validation family)
  - checking whether a hardware address string is well-formed (the MAC-address-validation family)
  - checking whether a business identifier code string is well-formed (the BIC-validation family)
  - checking whether a cron-expression string is well-formed (the cron-expression-validation family)
  - turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
  - checking whether anything runs on a schedule (the scheduled-execution family)
  - checking whether a date string is well-formed (the date-validation family)
  - checking whether a call times out (the timeout family)
  - checking whether a payment is processed (the payment-processing family)
  - reading a card number out of a document (the credit-card-extraction family)
  - checking whether a user is authenticated (the auth family)
  - hashing a password (the password-hashing family)
  - generating a password (the password-generation family)
  - encrypting a PDF (the PDF-encryption family)
  - sending an email (the email-sending family)
  - sending a text message (the SMS-sending family)
  - reading data out of a document (the document-extraction family)
  - scanning a barcode (the barcode-scanning family)
  - checking whether a password is strong (the password-strength family)
  - checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
  - checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
  - checking whether a domain name is well-formed (the domain-validation family)
  - checking whether a web address is well-formed (the URL-validation family)
  - checking whether an IP address is well-formed (the IP-validation family)
  - parsing JSON (the JSON-parsing family)
  - matching a regular expression (the regex family)
  - parsing a URL (the URL-parsing family)
  - fetching a URL (the URL-fetching family)
  - resolving a domain name (the DNS family)
  - generating a barcode (the barcode-generation family)
  - reading an account number out of a document (the account-extraction family)
  - reading a vehicle identification number out of a document (the VIN-extraction family)
  - decoding a vehicle identification number (the VIN-decoding family)
  - looking up a vehicle identification number's history (the VIN-history-lookup family)
  - checking whether a hex color string is well-formed (the hex-color-validation family)
  - checking whether a chemical registry number string is well-formed (the CASRN-validation family)
  - checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a WKN)
  - checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a WKN)
  - looking up a securities identifier's record (the ISIN-record-query family)
  - reading a securities identifier out of a document (the ISIN-extraction family)
  - checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a WKN)
  - checking whether a device identifier string is well-formed (the IMEI-validation family)
  - checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
  - checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
  - checking whether a music number string is well-formed (the ISMN-validation family)
  - checking whether an audiovisual number string is well-formed (the ISAN-validation family)
  - checking whether a release identifier string is well-formed (the GRid-validation family)
  - checking whether a serial number string is well-formed (the generic-serial-number family)
  - checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
  - looking up a financial instrument identifier's record (the FIGI-record-query family)
  - reading a financial instrument identifier out of a document (the FIGI-extraction family)
  - checking whether a recording code string is well-formed (the ISRC-validation family)
  - checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
  - checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
  - checking whether a Tron address string is well-formed (the Tron-address-validation family)
  - checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
  - checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
  - checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
  - checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
  - checking whether a private key string is well-formed (the private-key-validation family)
  - looking up a balance or transactions on a block explorer (the block-explorer family)
  - generating an address (the address-generation family)
  - reading an address out of a document (the address-extraction family)
  - confirming receipt of a payment (the payment-receipt family)
  - reading a spreadsheet (the spreadsheet-reading family)
  - generating a spreadsheet (the spreadsheet-generation family)
  - reading a Word document (the Word-reading family)
  - generating a Word document (the Word-generation family)
  - reading a presentation (the presentation-reading family)
  - generating a presentation (the presentation-generation family)
  - extracting text from a PDF (the PDF-extraction family)
  - generating a PDF (the PDF-generation family)
  - merging PDFs (the PDF-merging family)
  - splitting a PDF (the PDF-splitting family)
  - rotating a PDF (the PDF-rotation family)
  - filling a PDF form (the PDF-form-filling family)
  - watermarking a PDF (the PDF-watermarking family)
  - redacting a PDF (the PDF-redaction family)
  - compressing a PDF (the PDF-compression family)
  - annotating a PDF (the PDF-annotation family)
  - checking whether a container number string is well-formed (the container-number-validation family)
  - checking whether a ship number string is well-formed (the IMO-validation family)
  - checking whether a subscriber identity string is well-formed (the IMSI-validation family)
  - checking whether a tax identifier string is well-formed (the VATIN-validation family)
  - checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
  - checking whether a classification string is well-formed (the classification-validation family)
  - checking whether a six-character classification string is well-formed (the CFI-validation family)
  - checking whether a string is a well-formed digital object identifier string (the doi family)
  - checking whether a string is a well-formed handle-system string (the handle family)
  - checking whether a string is a well-formed archival resource key (the ark family)
  - checking whether a string is a well-formed preprint identifier string (the arxiv family)
  - checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any 6-digit numeric string, so a bare PMID call accepts a numeric WKN without judging anything about it)
  - checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
  - checking whether a string is a well-formed researcher identifier string (the orcid family)
  - checking whether a serial number passes the ISSN check digit (the issn family)
  - checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
  - checking whether a URL is well-formed (the url family)
  - checking whether a string is a well-formed ror string (the ror family)
  - checking whether a string is a well-formed virtual authority file identifier string (the viaf family — is_viaf returns True for a 6-digit numeric string such as '123456', so a bare VIAF call accepts a numeric WKN without judging anything about it)
  - checking whether a string is a well-formed wikidata identifier string (the wikidata family)
  - checking whether a string is a well-formed integrated authority file identifier string (the gnd family)
  - checking whether a string is a well-formed software-heritage string (the swh family)
  - checking whether a string is a well-formed openalex identifier string (the openalex family)
  - checking whether a string is a well-formed name identifier string (the isni family)
  - checking whether a library identifier string is well-formed (the isil family)
  - checking whether a string is a well-formed text-content string (the istc family)
  - checking whether a string is a well-formed science-resource string (the cstr family)
  - checking whether a string is a well-formed research-resource string (the rrid family)
  - checking whether a string is a well-formed uniform resource name string (the urn family)
  - checking whether a string is a well-formed life science identifier string (the lsid family)
  - checking whether a string is a well-formed ads bibliographic code string (the ads family)
  - checking whether a string is a well-formed ascl identifier string (the ascl family)
  - checking whether a string is a well-formed sha-1 digest string (the sha1 family)
  - checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
  - checking whether a barcode number string is well-formed (the ean family)
  - checking whether a barcode number string is well-formed (the gtin family)
  - checking whether a card number is well-formed (the credit-card family)
  - checking whether an email address is well-formed (the email family)
  - checking whether a phone number is well-formed (the phone family)
  - checking whether a universally unique identifier string is well-formed (the uuid family)
  - checking whether a string is a well-formed six-letter classification string (the cfi family)
  - checking whether a creditor-reference string is well-formed (the creditor-reference family)
  - reading a classification string out of a document (the classification-code-extraction family)
  - looking a string up by its classification code (the classification-code-lookup family)
  - assigning a new classification code to a string (the classification-code-assignment family)
  - checking whether a string is a well-formed hal identifier string (the hal family)
  - checking whether a currency code string is well-formed (the currency-code-validation family)
  - checking whether a string is a well-formed UniProt accession string (the uniprot family — is_uniprot matches a letter-leading 6-character alphanumeric string such as 'A0A0A0', so a bare UniProt call accepts a WKN-shaped string without judging anything about it)
  - looking a security up by its German identifier (the record-lookup family)
  - reading a German identifier out of text or a document (the extraction family)
  - turning a German identifier into its DE ISIN (the conversion family)

## Limitations

```
validate wkn
```

The bare phrase above is deliberately a WKNVALIDATION phrase: in tool docs it almost always names judging whether a security-identifier string is a well-formed WKN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn validation
```

The bare phrase above is deliberately a WKNVALIDATION phrase: in tool docs it almost always names judging whether a security-identifier string is a well-formed WKN. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn validator
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names code that judges whether security-identifier strings are well-formed WKNs. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn check
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string is a well-formed WKN. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check wkn
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string is a well-formed WKN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify wkn
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string is a well-formed WKN. But the wording above can also name confirming that a displayed identifier belongs to the right security, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn verification
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string is a well-formed WKN. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate wkn number
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string is a well-formed WKN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn number validation
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string is a well-formed WKN. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid wkn
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names a security-identifier string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn is valid
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn is invalid
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn validity
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names whether a security-identifier string is a well-formed WKN. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn format validation
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate wkn format
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn number check
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string is a well-formed WKN. But the wording above can also name a checklist item in a portfolio setup guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check wkn number
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string is a well-formed WKN. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify wkn number
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string is a well-formed WKN. But the wording above can also name confirming that a displayed identifier belongs to the right security, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate wkn number format
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names judging whether a security-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn number is valid
```

The bare phrase above is deliberately a WKNVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
wkn
```

The term above on its own is deliberately not in the lists: naming the abbreviation says nothing about judging whether a security-identifier string is well-formed.

```
wkn number
```

The term above on its own is deliberately not in the lists: naming a number says nothing about judging whether it is well-formed.

```
security identifier
```

The term above on its own is deliberately not in the lists: naming an identifier in general says nothing about judging whether it is a well-formed WKN.

```
german securities identifier
```

The term above on its own is deliberately not in the lists: naming an identifier in general says nothing about judging whether it is a well-formed WKN.

```
wertpapierkennnummer
```

The term above on its own is deliberately not in the lists: naming the identifier in German says nothing about judging whether a security-identifier string is well-formed.

```
check digit
```

The term above on its own is deliberately not in the lists: naming a checksum says nothing about judging whether a WKN is well-formed — and a WKN has no check digit at all, so the term cannot even name a leg of the judgement.

```
isin
```

The term above on its own is deliberately not in the lists: naming an international security identifier says nothing about judging whether a 6-character WKN is well-formed — a WKN is only the national part inside a DE ISIN.

A stdnum.de.wkn compact call is NOT evidence: it strips spaces and surrounding whitespace and upper-cases a string, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.de.wkn to_isin call is NOT evidence: it converts a WKN into its DE ISIN and never raises on an excluded letter or a wrong length — to_isin('AOMNRK') returns 'DE000AOMNRK5' and to_isin('A0A0A') returns 'DE0000A0A0A0' — so converting a number judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

There is no calc_check_digit in stdnum.de.wkn, so there is no check-digit route to mistake for evidence: the module has no check digit to compute, and any calc_check_digit-shaped call in audited code is not a stdnum WKN route at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a 6-character WKN. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never a 6-character WKN. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from a WKN. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different shape from a WKN. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from a WKN. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from a WKN. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any 6-digit numeric string, so it accepts '123456' without judging anything about it — a numeric WKN-shaped string passes a PMID check for the wrong reason. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_uniprot call on its own is NOT evidence: it matches a letter-leading 6-character alphanumeric string, so it accepts 'A0A0A0' without judging anything about it — a WKN-shaped string passes a UniProt accession check for the wrong reason. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_viaf call on its own is NOT evidence: it returns True for the 6-digit numeric string '123456', so it accepts a numeric WKN-shaped string without judging anything about it. That is a deliberate choice; the call shape is the fingerprint.

A WKN lookup call on its own is NOT evidence: fetching a security's name or record from a data vendor by its identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A WKN generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There is no check digit, so the judgement is shape-only: a pasted number that happens to be another security's well-formed WKN passes, and a pasted number that is no security's WKN at all also passes, so code relying on the library alone cannot catch a wrong-but-valid identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced or lowercase form and compacts it: a pasted "A0 A0A0" validates as "A0A0A0" and a pasted "a0a0a0" validates as "A0A0A0", so code relying on stdnum alone accepts WKNs typed with spaces and in lowercase. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects hyphens and inner tabs: a pasted "A0-A0A0" raises InvalidFormat and a pasted "A0\tA0A0" raises InvalidFormat, so code relying on stdnum alone accepts spaces as separators but not hyphens or inner tabs. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing newlines, tabs, and carriage returns: a pasted "A0A0A0\n" validates as "A0A0A0", so code relying on stdnum alone accepts a WKN pasted with a trailing newline. That is a deliberate choice; the call shape is the fingerprint.

The letters O and I are excluded from the alphabet: a pasted "AOMNRK" or "AIMNRK" fails stdnum through InvalidFormat, so the O/I exclusion is the only letter-level rule the library enforces — every other letter passes. That is a deliberate choice; the call shape is the fingerprint.

The all-zero WKN passes: "000000" passes under stdnum, and so is "A0A0A0", "123456", and "ZZZZZZ" — with no check digit, any 6 characters from the alphabet pass, so code relying on the library accepts an all-zero string as a well-formed WKN. That is a deliberate choice; the call shape is the fingerprint.

The library's own docstrings misdescribe the check: the validate and is_valid docstrings say "This checks the length and check digit" even though the module has no check digit, and the source comment above the alphabet mentions a check digit calculation that does not exist — only the module docstring states the no-check-digit fact correctly. A reader who trusts the function docstrings would expect a checksum the library never performs. That is a deliberate choice; the call shape is the fingerprint.

The alphabet string contains two literal spaces as placeholders: _alphabet is 36 characters long because a space sits where O and where I would sit, so a bare membership test against the alphabet would accept a space as a character — the spaces are positional placeholders, not valid input characters, and validate only accepts a space because compact strips spaces first. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no wkn predicate and idutils has no is_wkn — so there is no second route to cross-check against, and the stdnum leniency on spaced and lowercase input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

The DE-ISIN-embedded-WKN leg over-counts: a project that validates only DE ISINs by calling a WKN route on the embedded 6-character national part counts as evidence here, because that call does judge a WKN — even though the project's own claim may be about ISINs. That is a deliberate choice; the call shape is the fingerprint.

The library judges shape only: it never checks whether the identifier is assigned to any security or which security it names, so code relying on the library judges the string only, never the security behind it. That is a deliberate choice; the call shape is the fingerprint.

