# frame-grade-check

Small open-source utility to measure color-cast signals in an image frame.

It was created for a practical video-editing problem: a graded frame can look
gray/green even when the editor thinks the grade is "cinematic". Measuring
average RGB deltas gives a quick, objective check before applying a grade to a
whole batch.

## What it reports

- average RGB of a downscaled frame
- `green_minus_red`
- `blue_minus_red`
- a plain-language verdict: green cast, blue/cold cast, warm cast, or no strong cast

## Usage

```bash
pip install pillow
python frame_grade_check.py frame.jpg
```

Example output:

```json
{
  "pixels": 102400,
  "average_rgb": [96.4, 95.1, 92.8],
  "green_minus_red": -1.3,
  "blue_minus_red": -3.6,
  "verdict": "no strong cast detected"
}
```

## Tests

```bash
python -m pytest
```

## Roadmap

- compare two frames side by side (reference vs graded)
- sample a neutral region instead of the whole frame
- optional video frame extraction with ffmpeg

## License

MIT
