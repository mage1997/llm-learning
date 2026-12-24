"""Teaching demo of int8 quantization error."""

def quantize_int8(values):
    scale = max(abs(v) for v in values) / 127 or 1.0
    ints = [max(-127, min(127, round(v / scale))) for v in values]
    restored = [i * scale for i in ints]
    return ints, restored, scale

def main() -> None:
    ints, restored, scale = quantize_int8([0.2, -1.5, 3.0])
    print(ints, restored, scale)

if __name__ == "__main__":
    main()
