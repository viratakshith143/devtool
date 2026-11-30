# AI-assisted temperature conversion function

## Aim
Use an AI coding assistant responsibly to draft a small function, test it with three inputs, and document how the output was verified.

## Assistance disclosure
A Generative AI assistant helped draft the function and propose test values. I reviewed the formula and checked the output by running the program. The AI-generated suggestion was not accepted without verification.

## Source code
See `temperature_function.py`.

## Run
```bash
python temperature_function.py
```

## Sample output
```text
0 C = 32.0 F
25 C = 77.0 F
-40 C = -40.0 F
```

## Verification
The formula `F = (C × 9 / 5) + 32` was checked manually:
- 0°C gives 32°F.
- 25°C gives 77°F.
- -40°C gives -40°F.

## Conclusion
The exercise demonstrates how AI can assist with a small coding task while the student remains responsible for reviewing the logic and verifying test results.
