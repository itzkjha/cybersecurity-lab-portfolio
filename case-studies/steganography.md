# Synthetic steganography

## Objective

Hide and recover an original benign payload using low bits of synthetic pixel bytes.

## Scope

New in-memory 32 by 32 RGB buffer, a length-prefixed benign payload and synthetic BMP header; no private image, restricted challenge solution or Steghide output.

## Technical concepts

Concealment changes representation; confidentiality requires separate protection. Least-significant-bit encoding can be fragile and detectable.

## Methodology

Run the Python suite. Convert message bytes to bits, replace low pixel bits, extract in the same order, reassemble and compare payload. Construct and check a 54-byte header.

## Observed results

test_steganography_synthetic_bitmap_roundtrip passed: payload round-tripped, the pixel buffer changed and header length was 54 bytes.

## Defensive implications

Treat untrusted media as evidence that may carry additional content. Preserve originals and avoid claiming an apparently ordinary file is harmless from appearance alone.

## Evidence limitations

The test does not write/reopen a BMP, validate an image decoder, test recompression, measure capacity/resilience, implement encryption or establish undetectability. It is not a Steghide compatibility test.

## References and diagram

[Steghide documentation](https://steghide.sourceforge.net/documentation.php) supplies related concepts, not a claim that this code uses Steghide; [Python struct](https://docs.python.org/3/library/struct.html). See the [source-based diagram](../docs/architecture.md#synthetic-steganography).
