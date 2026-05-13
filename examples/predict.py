from phi_span_detector import detect_phi_spans, redact_text


def main() -> None:
    text = (
        "Patient John Smith (MRN: 001-23-4567) visited "
        "Boston Medical Center on 12/19/2025."
    )
    spans = detect_phi_spans(text)
    safe_text = redact_text(text, spans)

    print("Original:")
    print(text)
    print()
    print("Spans:")
    for span in spans:
        print(span)
    print()
    print("Redacted:")
    print(safe_text)


if __name__ == "__main__":
    main()

