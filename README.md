# UnlimitedBD Visual Reuse Auditor

Created and owned by Shoukhin.

Measure exact and near-duplicate visual fingerprints across a new video timeline and a supplied archive, with duration-weighted review flags.

## Quick start

Python 3.10+; standard library only. Run the synthetic example:

```sh
python tool.py example.json
python -m unittest -v
```

## Example input

```json
{
  "distance": 2,
  "max_reuse_fraction": 0.25,
  "archive": [
    "0000000000000000"
  ],
  "shots": [
    {
      "hash": "0000000000000001",
      "duration_ms": 1000
    },
    {
      "hash": "ffffffffffffffff",
      "duration_ms": 4000
    }
  ]
}
```

The JSON output is advisory; exit code 0 means the input was processed, not that the audit approved release. Evaluate the reported decision explicitly. Exit code 2 means invalid input.

## Scope and limitations

Consumes externally computed 64-bit perceptual hashes; does not extract frames or establish copyright, semantic originality or artistic quality. Similarity is a review signal.

This standalone original community implementation has no production credentials, external API calls or private deployment data. It does not certify the private production system. All example identifiers and digests are synthetic.

## Search topics

#VideoQuality #PerceptualHash #Deduplication #VisualAudit #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
